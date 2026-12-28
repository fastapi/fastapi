from io import BytesIO

import anyio
import pytest
from fastapi import APIRouter, BackgroundTasks, Depends, FastAPI, Request, Response
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import EventSourceResponse, StreamingResponse
from fastapi.security import HTTPBearer
from fastapi.testclient import TestClient


def test_head_uses_get_without_changing_openapi():
    app = FastAPI()

    @app.get("/items/{item_id}", status_code=202)
    async def read_item(item_id: int, request: Request, response: Response):
        response.headers["X-Method"] = request.method
        return {"id": item_id}

    client = TestClient(app)
    get = client.get("/items/42")
    head = client.head("/items/42")
    assert head.status_code == get.status_code == 202
    assert head.content == b""
    assert head.headers["content-length"] == str(len(get.content))
    assert head.headers["content-type"] == get.headers["content-type"]
    assert head.headers["x-method"] == "HEAD"
    assert client.head("/items/invalid").status_code == 422
    assert client.post("/items/42").headers["allow"] == "GET, HEAD"
    path = app.openapi()["paths"]["/items/{item_id}"]
    assert set(path) == {"get"}
    assert path["get"]["operationId"] == "read_item_items__item_id__get"


def test_head_uses_first_get_across_nested_routers():
    app = FastAPI()
    parent = APIRouter()
    child = APIRouter()

    @app.post("/api/items")
    @child.post("/items")
    async def create_item():  # pragma: no cover
        pass

    @child.get("/items")
    async def read_items():
        return []

    parent.include_router(child, dependencies=[Depends(HTTPBearer())])
    app.include_router(parent, prefix="/api")

    @app.get("/api/items")
    async def other_items():  # pragma: no cover
        pass

    client = TestClient(app)
    response = client.head("/api/items")
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"
    response = client.head("/api/items", headers={"Authorization": "Bearer token"})
    assert response.status_code == 200


@pytest.mark.parametrize("head_first", [False, True])
def test_explicit_head_wins_across_routers(head_first):
    app = FastAPI()
    get_router = APIRouter()
    head_router = APIRouter()

    @get_router.get("/items")
    async def read_items():  # pragma: no cover
        pass

    @head_router.head("/items", status_code=204)
    async def head_items():
        pass

    routers = [head_router, get_router] if head_first else [get_router, head_router]
    for router in routers:
        app.include_router(router)
    assert TestClient(app).head("/items").status_code == 204
    assert set(app.openapi()["paths"]["/items"]) == {"get", "head"}


def test_head_requires_get():
    app = FastAPI()

    @app.post("/items")
    async def create_item():  # pragma: no cover
        pass

    response = TestClient(app).head("/items")
    assert response.status_code == 405
    assert response.headers["allow"] == "POST"


def test_head_does_not_consume_streams():
    app = FastAPI()
    events = []

    @app.get("/events", response_class=EventSourceResponse)
    @app.get("/jsonl")
    @app.get("/stream", response_class=StreamingResponse)
    async def stream():
        events.append("iterated")
        yield "data"

    client = TestClient(app)
    sse = client.head("/events")
    assert sse.headers["content-type"] == "text/event-stream; charset=utf-8"
    assert sse.headers["cache-control"] == "no-cache"
    assert client.head("/jsonl").headers["content-type"] == "application/jsonl"
    assert client.head("/stream").status_code == 200
    assert events == []
    assert client.get("/stream").content == b"data"


@pytest.mark.parametrize("read_first", [anext, lambda stream: stream.__anext__()])
def test_head_with_response_that_reads_first_chunk(read_first):
    app = FastAPI()
    sender, receiver = anyio.create_memory_object_stream[bytes](1)
    with sender:
        sender.send_nowait(b"data")

    class ReadAheadResponse(StreamingResponse):
        async def stream_response(self, send):
            try:
                assert await read_first(self.body_iterator) == b""
                assert [chunk async for chunk in self.body_iterator] == []
                await super().stream_response(send)
            finally:
                if close := getattr(self.body_iterator, "close", None):
                    close()

    @app.get("/stream")
    async def read_stream():
        return ReadAheadResponse(receiver)

    assert TestClient(app).head("/stream").status_code == 200
    assert receiver.statistics().current_buffer_used == 1
    assert receiver.statistics().open_receive_streams == 0


def test_head_preserves_stream_cleanup():
    app = FastAPI()
    file = BytesIO(b"data")
    positions = []

    class Download(StreamingResponse):
        async def __call__(self, scope, receive, send):
            try:
                await super().__call__(scope, receive, send)
            finally:
                if aclose := getattr(self.body_iterator, "aclose", None):
                    await aclose()

    def record_position():
        positions.append(file.tell())

    @app.get("/stream")
    async def read_stream(tasks: BackgroundTasks):
        tasks.add_task(record_position)
        return Download(
            anyio.wrap_file(file), status_code=202, headers={"X-Stream": "yes"}
        )

    response = TestClient(app).head("/stream")
    assert response.status_code == 202
    assert response.headers["x-stream"] == "yes"
    assert "content-length" not in response.headers
    assert positions == [0]
    assert file.closed


def test_head_preserves_compressed_stream_headers():
    app = FastAPI()
    app.add_middleware(GZipMiddleware)

    @app.get("/download")
    async def download():
        return StreamingResponse([b"x" * 1000], headers={"Content-Length": "1000"})

    client = TestClient(app, headers={"Accept-Encoding": "gzip"})
    get = client.get("/download")
    head = client.head("/download")
    assert get.headers["content-encoding"] == "gzip"
    assert head.headers == get.headers
