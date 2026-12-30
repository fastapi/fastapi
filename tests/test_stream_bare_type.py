import json
from collections import abc
from decimal import Decimal
from types import SimpleNamespace
from typing import Annotated, Any, AsyncIterable, Generator, Iterable  # noqa: UP035
from unittest.mock import Mock, PropertyMock

import pytest
from fastapi import APIRouter, FastAPI
from fastapi.dependencies.utils import get_stream_item_type
from fastapi.responses import EventSourceResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel, PlainSerializer
from typing_extensions import TypeAliasType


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


PriceIterator = TypeAliasType("PriceIterator", abc.Iterator[Decimal])
PriceIterable = TypeAliasType("PriceIterable", abc.Iterable[Decimal])
PriceGenerator = TypeAliasType("PriceGenerator", abc.Generator[Decimal, None, None])


@pytest.mark.parametrize(
    ("annotation", "expected"),
    [
        (abc.Iterator, b'"12.34"\n'),
        (abc.Iterable, b"12.34\n"),
        (abc.Generator, b"12.34\n"),
        (Iterable, b'"12.34"\n'),
        (Annotated[abc.Iterator, "prices"], b'"12.34"\n'),
        (Annotated[abc.Iterable, "prices"], b"12.34\n"),
        (Annotated[Iterable, "prices"], b"12.34\n"),
        (Annotated[Generator, "prices"], b"12.34\n"),
        (Annotated[abc.Iterable[Any], "prices"], b"12.34\n"),
        (Annotated[abc.Iterable[Decimal], "prices"], b'"12.34"\n'),
        (PriceIterator, b'"12.34"\n'),
        (PriceIterable, b"12.34\n"),
        (PriceGenerator, b"12.34\n"),
    ],
)
def test_jsonl_sync_stream_encoding(annotation, expected):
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


def test_sse_annotated_generator_with_any_items():
    app = FastAPI()

    @app.get("/events", response_class=EventSourceResponse)
    def events() -> Annotated[abc.Generator[Any, None, None], "events"]:
        yield SimpleNamespace(value=1)

    assert TestClient(app).get("/events").content == b'data: {"value": 1}\n\n'


def test_unresolved_stream_alias():
    # The lazy `type` statement requires Python 3.12.
    alias = Mock(spec=TypeAliasType)
    type(alias).__value__ = PropertyMock(side_effect=NameError)
    assert get_stream_item_type(alias) is None


ItemId = Annotated[int, PlainSerializer(str, return_type=str)]
ItemStream = TypeAliasType("ItemStream", abc.AsyncIterable[ItemId])
ItemIterator = TypeAliasType("ItemIterator", abc.AsyncIterator[ItemId])
ItemGenerator = TypeAliasType(
    "ItemGenerator", Annotated[abc.AsyncGenerator[ItemId, None], "item IDs"]
)


@pytest.mark.parametrize(
    "annotation",
    [
        Annotated[abc.AsyncIterator[ItemId], "item IDs"],
        ItemStream,
        Annotated[ItemIterator, "item IDs"],
        ItemGenerator,
    ],
)
def test_stream_preserves_item_metadata(annotation):
    app = FastAPI()

    @app.get("/jsonl")
    @app.get("/sse", response_class=EventSourceResponse)
    async def items() -> annotation:
        yield 1

    client = TestClient(app)
    assert client.get("/jsonl").content == b'"1"\n'
    assert client.get("/sse").content == b'data: "1"\n\n'
    response = app.openapi()["paths"]["/jsonl"]["get"]["responses"]["200"]
    assert response["content"]["application/jsonl"]["itemSchema"]["type"] == "string"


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
