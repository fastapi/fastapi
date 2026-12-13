from contextlib import asynccontextmanager
from typing import Annotated

import pytest
from anyio import create_task_group
from fastapi import APIRouter, Depends, FastAPI, Request, WebSocket
from fastapi.exceptions import DependencyScopeError
from fastapi.testclient import TestClient


def test_nested_lifespan_dependencies():
    events = []
    app = FastAPI()
    router = APIRouter()

    def connection():
        events.append("open db")
        yield {"count": 0}
        events.append("close db")

    Connection = Annotated[dict, Depends(connection, scope="lifespan")]

    async def websocket_connection(conn: Connection):
        async with create_task_group():
            events.append("open websocket")
            yield conn
            events.append("close websocket")

    def count(value: int, conn: Connection):
        conn["count"] += value
        return conn["count"]

    @router.get("/{value}")
    def read_count(total: Annotated[int, Depends(count)]):
        return total

    @router.websocket("/ws")
    async def read_ws(
        websocket: WebSocket,
        conn: Annotated[dict, Depends(websocket_connection, scope="lifespan")],
    ):
        await websocket.accept()
        await websocket.send_json(conn["count"])

    v1 = APIRouter()
    v1.include_router(router, prefix="/a")
    v1.include_router(router, prefix="/b")
    api = APIRouter()
    api.include_router(v1, prefix="/v1")
    app.include_router(api, prefix="/api")
    startup = ["open db", "open websocket"]
    with TestClient(app) as client:
        assert events == startup
        assert "lifespan_dependencies" in client.app_state["fastapi"]
        assert client.get("/api/v1/a/2").json() == 2
        assert client.get("/api/v1/b/3").json() == 5
        with client.websocket_connect("/api/v1/b/ws") as ws:
            assert ws.receive_json() == 5
        with TestClient(app) as other:
            assert other.get("/api/v1/a/1").json() == 1
        assert client.get("/api/v1/a/1").json() == 6
    assert events == startup * 2 + ["close websocket", "close db"] * 2


def test_including_fastapi_router_initializes_lifespan_dependency_once():
    events = []

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        events.append("child startup")
        yield
        events.append("child shutdown")

    def resource():
        events.append("open")
        yield "ready"
        events.append("close")

    child = FastAPI(lifespan=lifespan)

    @child.get("/")
    def read(value: Annotated[str, Depends(resource, scope="lifespan")]):
        return value

    parent = FastAPI()
    parent.include_router(
        child.router, dependencies=[Depends(resource, scope="lifespan")]
    )

    for app in (parent, child):
        events.clear()
        with TestClient(app) as client:
            assert events == ["open", "child startup"]
            assert client.get("/").json() == "ready"
        assert events == ["open", "child startup", "child shutdown", "close"]


def test_startup_failure_unwinds_without_requests():
    events = []

    async def resource():
        events.append("open")
        try:
            yield
        finally:
            events.append("closed")

    def prepare():
        events.append("include")

    def fail():
        raise RuntimeError("startup failed")

    app = FastAPI(dependencies=[Annotated[None, Depends(resource, scope="lifespan")]])
    router = APIRouter(dependencies=[Depends(fail, scope="lifespan")])
    parent = APIRouter()
    parent.include_router(router, dependencies=[Depends(prepare, scope="lifespan")])
    app.include_router(parent)
    with pytest.raises(RuntimeError, match="startup failed"), TestClient(app):
        pytest.fail("startup succeeded")  # pragma: no cover
    assert events == ["open", "include", "closed"]


def test_overrides_are_resolved_at_startup():
    events = []

    def unused():
        pytest.fail("original dependency ran")  # pragma: no cover

    def parent(value: Annotated[str, Depends(unused, scope="lifespan")]):
        return value  # pragma: no cover

    def resource():
        pytest.fail("overridden resource ran")  # pragma: no cover

    async def replacement():
        events.append("override")
        return "value"

    def override(value: Annotated[str, Depends(resource, scope="lifespan")]):
        return value

    app = FastAPI()
    app.dependency_overrides[parent] = override
    app.dependency_overrides[resource] = replacement

    @app.get("/")
    def read(value: Annotated[str, Depends(parent)]):
        return value

    with TestClient(app) as client:
        assert events == ["override"]
        assert client.get("/").json() == "value"
    assert events == ["override"]


def test_lifespan_dependency_requires_active_lifespan():
    app = FastAPI()
    child = FastAPI()

    @app.get("/")
    @child.get("/")
    def read(value: Annotated[str, Depends(lambda: "value", scope="lifespan")]):
        return value

    app.mount("/child", child)
    with TestClient(app) as client:
        assert client.get("/").json() == "value"
        with pytest.raises(DependencyScopeError):
            client.get("/child/")
    with pytest.raises(DependencyScopeError, match="run the application's lifespan"):
        client.get("/")


def test_invalid_lifespan_dependencies():
    app = FastAPI()

    def from_request(request: Request):
        return request  # pragma: no cover

    def from_dependency(value: Annotated[str, Depends(lambda: "value")]):
        return value  # pragma: no cover

    for dep, param in ((from_request, "request"), (from_dependency, "value")):
        with pytest.raises(DependencyScopeError, match=f'requires "{param}"'):
            app.get("/", dependencies=[Depends(dep, scope="lifespan")])(lambda: None)

    with pytest.raises(ValueError, match="use_cache=True"):
        Depends(from_request, scope="lifespan", use_cache=False)
