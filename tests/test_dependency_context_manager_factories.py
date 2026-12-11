from contextlib import asynccontextmanager, contextmanager, nullcontext
from typing import Annotated

import pytest
from fastapi import BackgroundTasks, Depends, FastAPI
from fastapi.testclient import TestClient


def test_decorated_factories_resolve_dependencies_and_follow_scope():
    app = FastAPI()
    events = []

    @contextmanager
    def open_sync(name: str):
        events.append("enter sync")
        try:
            yield name
        finally:
            events.append("exit sync")

    @asynccontextmanager
    async def open_async(name: Annotated[str, Depends(open_sync)]):
        events.append("enter async")
        try:
            yield f"hello {name}"
        finally:
            events.append("exit async")

    @app.get("/")
    async def endpoint(
        greeting: Annotated[str, Depends(open_async, scope="function")],
        name: Annotated[str, Depends(open_sync)],
        tasks: BackgroundTasks,
    ):
        tasks.add_task(events.append, "background")
        return [greeting, name]

    with TestClient(app) as client:
        for name in ("one", "two"):
            response = client.get("/", params={"name": name})
            assert response.json() == [f"hello {name}", name]
            assert events == [
                "enter sync",
                "enter async",
                "exit async",
                "background",
                "exit sync",
            ]
            events.clear()


def test_decorated_factories_receive_endpoint_exception():
    app = FastAPI()
    caught = []
    error = ValueError("from endpoint")

    @contextmanager
    def open_sync():
        try:
            yield
        except ValueError as exc:
            caught.append(("sync", exc))
            raise

    @asynccontextmanager
    async def open_async():
        try:
            yield
        except ValueError as exc:
            caught.append(("async", exc))
            raise

    @app.get("/", dependencies=[Depends(open_sync), Depends(open_async)])
    async def endpoint():
        raise error

    with pytest.raises(ValueError, match="from endpoint"):
        TestClient(app).get("/")
    assert caught == [("async", error), ("sync", error)]


def test_decorated_factory_as_lifespan_override():
    app = FastAPI()
    opened = []
    closed = []

    def original():
        raise AssertionError("Expected the override")  # pragma: no cover

    @asynccontextmanager
    async def open_resource():
        resource = len(opened) + 1
        opened.append(resource)
        yield resource
        closed.append(resource)

    app.dependency_overrides[original] = open_resource

    @app.get("/")
    async def endpoint(resource: Annotated[int, Depends(original, scope="lifespan")]):
        return resource

    for number in (1, 2):
        with TestClient(app) as client:
            assert opened == list(range(1, number + 1))
            for _ in range(2):
                assert client.get("/").json() == number
            assert closed == list(range(1, number))
        assert closed == opened


def test_ordinary_dependencies_can_return_a_context_manager():
    app = FastAPI()
    shared = nullcontext("entered")

    def get_shared():
        return shared

    async def get_shared_async():
        return shared

    @app.get("/")
    async def endpoint(
        sync=Depends(get_shared), asynchronous=Depends(get_shared_async)
    ):
        return sync is shared and asynchronous is shared

    assert TestClient(app).get("/").json() is True


def test_context_manager_class_is_injected_as_an_instance():
    app = FastAPI()

    @app.get("/")
    def endpoint(manager=Depends(nullcontext)):
        return isinstance(manager, nullcontext)

    assert TestClient(app).get("/").json() is True
