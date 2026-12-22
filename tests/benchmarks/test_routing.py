import asyncio
import sys

import pytest
from fastapi import APIRouter, FastAPI, Request, Response
from starlette.types import Message

if "--codspeed" not in sys.argv:
    pytest.skip(
        "Benchmark tests are skipped by default; run with --codspeed.",
        allow_module_level=True,
    )

GROUP_COUNT = 30
ROUTES_PER_GROUP = 20
FIRST_PATH = "/api/v1/groups/00/items/00/42"
LAST_PATH = f"/api/v1/groups/{GROUP_COUNT - 1:02}/items/{ROUTES_PER_GROUP - 1:02}/42"


async def read_item(request: Request) -> Response:
    return Response(request.path_params["item_id"])


def _add_routes(router: FastAPI | APIRouter, prefix: str = "") -> None:
    for index in range(ROUTES_PER_GROUP):
        router.add_api_route(f"{prefix}/items/{index:02}/{{item_id}}", read_item)


def _create_app(layout: str) -> FastAPI:
    app = FastAPI(openapi_url=None)
    parent = APIRouter()
    for group in range(GROUP_COUNT):
        group_path = f"/groups/{group:02}"
        prefix = f"/api/v1{group_path}"
        if layout == "flat":
            _add_routes(app, prefix)
        elif layout == "single-router":
            _add_routes(parent, prefix)
        elif layout == "router-prefix":
            router = APIRouter(prefix=prefix)
            _add_routes(router)
            app.include_router(router)
        elif layout == "path-prefix":
            router = APIRouter()
            _add_routes(router, prefix)
            app.include_router(router)
        else:
            router = APIRouter()
            _add_routes(router)
            if layout == "include-prefix":
                app.include_router(router, prefix=prefix)
            elif layout == "nested":
                parent.include_router(router, prefix=group_path)
            elif layout == "dynamic-prefix":
                app.include_router(router, prefix="/api/{version}" + group_path)
            else:
                raise ValueError(layout)
    if layout == "nested":
        app.include_router(parent, prefix="/api/v1")
    elif layout == "single-router":
        app.include_router(parent)
    return app


@pytest.fixture(
    scope="module",
    params=[
        "flat",
        "include-prefix",
        "router-prefix",
        "path-prefix",
        "nested",
        "single-router",
        "dynamic-prefix",
    ],
)
def app(request: pytest.FixtureRequest) -> FastAPI:
    return _create_app(request.param)


async def _get(app: FastAPI, path: str) -> tuple[int, bytes]:
    # Dispatch directly through ASGI to keep client overhead out of the measurement.
    messages: list[Message] = []

    async def receive() -> Message:
        return {"type": "http.request", "body": b""}

    async def send(message: Message) -> None:
        messages.append(message)

    await app(
        {
            "type": "http",
            "method": "GET",
            "path": path,
            "headers": [],
            "query_string": b"",
        },
        receive,
        send,
    )
    return messages[0]["status"], messages[1]["body"]


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        pytest.param(FIRST_PATH, (200, b"42"), id="first-route"),
        pytest.param(LAST_PATH, (200, b"42"), id="last-route"),
        pytest.param("/api/v1/missing", (404, b'{"detail":"Not Found"}'), id="404"),
    ],
)
def test_routing(
    benchmark, app: FastAPI, path: str, expected: tuple[int, bytes]
) -> None:
    with asyncio.Runner() as runner:

        def request() -> tuple[int, bytes]:
            return runner.run(_get(app, path))

        assert request() == expected
        assert benchmark(request) == expected


@pytest.mark.parametrize("layout", ["include-prefix", "router-prefix", "path-prefix"])
def test_first_request(benchmark, layout: str) -> None:
    # Each round needs fresh route caches. Keep registration outside the measurement.
    def setup():
        return (_create_app(layout),), {}

    with asyncio.Runner() as runner:

        def request(app: FastAPI) -> tuple[int, bytes]:
            return runner.run(_get(app, LAST_PATH))

        assert benchmark.pedantic(request, setup=setup) == (200, b"42")
