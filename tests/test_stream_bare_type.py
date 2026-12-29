import json
from collections import abc
from decimal import Decimal
from typing import AsyncIterable, Iterable  # noqa: UP035 to test coverage

import pytest
from fastapi import APIRouter, FastAPI
from fastapi.responses import EventSourceResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    optional: str | None = None


app = FastAPI()


@app.get("/items/stream-bare-async")
async def stream_bare_async() -> AsyncIterable:
    yield {"name": "foo"}


@app.get("/items/stream-bare-sync")
def stream_bare_sync() -> Iterable:
    yield {"name": "bar"}


router = APIRouter()


@router.get("/events-jsonl", response_model_exclude_none=True)
async def stream_events_jsonl() -> AsyncIterable[Item]:
    yield Item(name="foo")


app.include_router(router, prefix="/api")

client = TestClient(app)


def test_stream_bare_async_iterable():
    response = client.get("/items/stream-bare-async")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/jsonl"
    lines = [json.loads(line) for line in response.text.strip().splitlines()]
    assert lines == [{"name": "foo"}]


def test_stream_bare_sync_iterable():
    response = client.get("/items/stream-bare-sync")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/jsonl"
    lines = [json.loads(line) for line in response.text.strip().splitlines()]
    assert lines == [{"name": "bar"}]


@pytest.mark.parametrize(
    ("annotation", "expected"),
    [
        (abc.Iterator, b'"12.34"\n'),
        (abc.Iterable, b"12.34\n"),
        (abc.Generator, b"12.34\n"),
    ],
)
def test_jsonl_bare_sync_stream(annotation, expected):
    app = FastAPI()

    @app.get("/prices")
    def prices() -> annotation:
        yield Decimal("12.34")

    assert TestClient(app).get("/prices").content == expected


@pytest.mark.parametrize(
    "annotation", [abc.AsyncIterable, abc.AsyncIterator, abc.AsyncGenerator]
)
def test_sse_bare_async_stream(annotation):
    app = FastAPI()

    @app.get("/events", response_class=EventSourceResponse)
    async def events() -> annotation:
        yield 1

    assert TestClient(app).get("/events").content == b"data: 1\n\n"
    response = app.openapi()["paths"]["/events"]["get"]["responses"]["200"]
    schema = response["content"]["text/event-stream"]["itemSchema"]
    assert "contentSchema" in schema["properties"]["data"]


def test_jsonl_router_typed_stream():
    response = client.get("/api/events-jsonl")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/jsonl"
    lines = [json.loads(line) for line in response.text.strip().splitlines()]
    assert lines == [{"name": "foo"}]


def test_jsonl_router_typed_openapi_schema():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    paths = response.json()["paths"]
    jsonl_response = paths["/api/events-jsonl"]["get"]["responses"]["200"]
    assert jsonl_response == {
        "description": "Successful Response",
        "content": {
            "application/jsonl": {"itemSchema": {"$ref": "#/components/schemas/Item"}}
        },
    }
