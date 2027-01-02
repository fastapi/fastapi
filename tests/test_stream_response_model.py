import json
from collections.abc import AsyncIterable, Generator, Iterable
from decimal import Decimal
from typing import Annotated

import pytest
from fastapi import APIRouter, FastAPI
from fastapi.exceptions import ResponseValidationError
from fastapi.responses import EventSourceResponse, StreamingResponse
from fastapi.sse import ServerSentEvent
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field, PlainSerializer
from typing_extensions import TypeAliasType


class ItemInternal(BaseModel):
    name: str
    secret: str
    optional: str | None = None
    default_value: str = "default"


class ItemPublic(BaseModel):
    name: str
    optional: str | None = None


class ItemSub(ItemPublic):
    secret: str


class AliasedItem(BaseModel):
    item_name: str = Field(alias="itemName")
    secret: str = "hidden"


ItemId = Annotated[int, PlainSerializer(str, return_type=str)]
ItemPublicStream = TypeAliasType("ItemPublicStream", AsyncIterable[ItemPublic])


def _parse_jsonl(text: str) -> list[dict]:
    return [json.loads(line) for line in text.strip().splitlines()]


def _parse_sse_data(text: str) -> list[dict]:
    return [
        json.loads(line.removeprefix("data: "))
        for line in text.strip().splitlines()
        if line.startswith("data: ")
    ]


def test_jsonl_explicit_response_model_and_exclude_none():
    app = FastAPI()

    @app.get(
        "/items",
        response_model=ItemPublic,
        response_model_exclude_none=True,
    )
    async def stream_items() -> AsyncIterable[ItemInternal]:
        yield ItemInternal(name="non-subclass", secret="s1")
        yield ItemSub(name="subclass", secret="s2", optional="present")
        yield {"name": "dict", "secret": "s3", "optional": None}

    client = TestClient(app)
    response = client.get("/items")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/jsonl"
    assert _parse_jsonl(response.text) == [
        {"name": "non-subclass"},
        {"name": "subclass", "optional": "present"},
        {"name": "dict"},
    ]

    item_schema = app.openapi()["paths"]["/items"]["get"]["responses"]["200"][
        "content"
    ]["application/jsonl"]["itemSchema"]
    assert item_schema == {"$ref": "#/components/schemas/ItemPublic"}
    assert "ItemPublic" in app.openapi()["components"]["schemas"]
    assert "ItemInternal" not in app.openapi()["components"]["schemas"]


def test_jsonl_explicit_response_model_filters():
    app = FastAPI()

    @app.get(
        "/exclude",
        response_model=ItemInternal,
        response_model_exclude={"secret"},
    )
    def stream_exclude() -> Iterable[ItemInternal]:
        yield ItemInternal(name="a", secret="s3cr3t")

    @app.get(
        "/include",
        response_model=ItemInternal,
        response_model_include={"name"},
    )
    async def stream_include():
        yield ItemInternal(name="a", secret="s3cr3t")

    @app.get(
        "/exclude-unset",
        response_model=ItemInternal,
        response_model_exclude_unset=True,
    )
    async def stream_exclude_unset():
        yield ItemInternal(name="a", secret="s3cr3t")

    @app.get(
        "/exclude-defaults",
        response_model=ItemInternal,
        response_model_exclude_defaults=True,
    )
    async def stream_exclude_defaults():
        yield ItemInternal(name="a", secret="s3cr3t", default_value="default")

    @app.get(
        "/by-alias",
        response_model=AliasedItem,
        response_model_exclude={"secret"},
        response_model_by_alias=True,
    )
    async def stream_by_alias():
        yield {"itemName": "widget", "secret": "s3cr3t"}

    @app.get(
        "/by-name",
        response_model=AliasedItem,
        response_model_exclude={"secret"},
        response_model_by_alias=False,
    )
    async def stream_by_name():
        yield {"itemName": "widget", "secret": "s3cr3t"}

    client = TestClient(app)
    assert _parse_jsonl(client.get("/exclude").text) == [
        {"name": "a", "optional": None, "default_value": "default"}
    ]
    assert _parse_jsonl(client.get("/include").text) == [{"name": "a"}]
    assert _parse_jsonl(client.get("/exclude-unset").text) == [
        {"name": "a", "secret": "s3cr3t"}
    ]
    assert _parse_jsonl(client.get("/exclude-defaults").text) == [
        {"name": "a", "secret": "s3cr3t"}
    ]
    assert _parse_jsonl(client.get("/by-alias").text) == [{"itemName": "widget"}]
    assert _parse_jsonl(client.get("/by-name").text) == [{"item_name": "widget"}]


def test_sse_explicit_response_model_and_openapi():
    app = FastAPI()

    @app.get(
        "/sse-async",
        response_class=EventSourceResponse,
        response_model=ItemPublic,
        response_model_exclude_none=True,
    )
    async def sse_async():
        yield ItemInternal(name="alpha", secret="hidden")
        yield ItemInternal(name="beta", secret="hidden", optional="note")

    @app.get(
        "/sse-sync",
        response_class=EventSourceResponse,
        response_model=ItemInternal,
        response_model_exclude={"secret", "optional", "default_value"},
    )
    def sse_sync():
        yield ItemInternal(name="gamma", secret="hidden")

    client = TestClient(app)
    assert _parse_sse_data(client.get("/sse-async").text) == [
        {"name": "alpha"},
        {"name": "beta", "optional": "note"},
    ]
    assert _parse_sse_data(client.get("/sse-sync").text) == [{"name": "gamma"}]

    sse_response = app.openapi()["paths"]["/sse-async"]["get"]["responses"]["200"]
    assert sse_response == {
        "description": "Successful Response",
        "content": {
            "text/event-stream": {
                "itemSchema": {
                    "type": "object",
                    "properties": {
                        "data": {
                            "type": "string",
                            "contentMediaType": "application/json",
                            "contentSchema": {
                                "$ref": "#/components/schemas/ItemPublic"
                            },
                        },
                        "event": {"type": "string"},
                        "id": {"type": "string"},
                        "retry": {"type": "integer", "minimum": 0},
                    },
                    "required": ["data"],
                }
            }
        },
    }


def test_sse_explicit_response_model_allows_mixed_sse_event():
    app = FastAPI()

    @app.get(
        "/sse-mixed",
        response_class=EventSourceResponse,
        response_model=ItemPublic,
        response_model_exclude_none=True,
    )
    async def sse_mixed():
        yield ItemInternal(name="plain", secret="hidden")
        yield ServerSentEvent(data="custom", event="special")

    response = TestClient(app).get("/sse-mixed")
    assert response.status_code == 200
    assert "event: special\n" in response.text
    assert 'data: "custom"\n' in response.text
    assert 'data: {"name":"plain"}\n' in response.text


@pytest.mark.parametrize(
    "model",
    [
        AsyncIterable[ItemPublic],
        Iterable[ItemPublic],
        ItemPublicStream,
        Annotated[AsyncIterable[ItemPublic], "stream of items"],
    ],
)
def test_explicit_stream_response_model_unwraps_item_type(model):
    app = FastAPI()

    @app.get("/jsonl", response_model=model, response_model_exclude_none=True)
    async def jsonl():
        yield ItemInternal(name="a", secret="s3cr3t")

    @app.get(
        "/sse",
        response_class=EventSourceResponse,
        response_model=model,
        response_model_exclude_none=True,
    )
    async def sse():
        yield ItemInternal(name="b", secret="s3cr3t")

    client = TestClient(app)
    assert _parse_jsonl(client.get("/jsonl").text) == [{"name": "a"}]
    assert _parse_sse_data(client.get("/sse").text) == [{"name": "b"}]

    paths = app.openapi()["paths"]
    assert paths["/jsonl"]["get"]["responses"]["200"]["content"]["application/jsonl"][
        "itemSchema"
    ] == {"$ref": "#/components/schemas/ItemPublic"}
    assert paths["/sse"]["get"]["responses"]["200"]["content"]["text/event-stream"][
        "itemSchema"
    ]["properties"]["data"]["contentSchema"] == {
        "$ref": "#/components/schemas/ItemPublic"
    }


def test_explicit_annotated_item_response_model_preserves_metadata():
    app = FastAPI()

    @app.get("/ids", response_model=ItemId)
    async def stream_ids():
        yield 42

    assert TestClient(app).get("/ids").content == b'"42"\n'
    assert (
        app.openapi()["paths"]["/ids"]["get"]["responses"]["200"]["content"][
            "application/jsonl"
        ]["itemSchema"]["type"]
        == "string"
    )


def test_explicit_list_response_model_not_unwrapped():
    app = FastAPI()

    @app.get(
        "/batches",
        response_model=list[ItemPublic],
        response_model_exclude_none=True,
    )
    async def stream_batches():
        yield [ItemInternal(name="a", secret="s1"), ItemInternal(name="b", secret="s2")]

    assert _parse_jsonl(TestClient(app).get("/batches").text) == [
        [{"name": "a"}, {"name": "b"}]
    ]
    assert app.openapi()["paths"]["/batches"]["get"]["responses"]["200"]["content"][
        "application/jsonl"
    ]["itemSchema"] == {
        "type": "array",
        "items": {"$ref": "#/components/schemas/ItemPublic"},
        "title": "Streamitem Stream Batches Batches Get",
    }


def test_explicit_response_model_none_disables_validation_and_schema():
    app = FastAPI()

    @app.get("/jsonl", response_model=None)
    async def jsonl() -> AsyncIterable[ItemPublic]:
        yield {"extra": 1}

    @app.get("/sse", response_class=EventSourceResponse, response_model=None)
    async def sse() -> AsyncIterable[ItemPublic]:
        yield {"extra": 2}

    client = TestClient(app)
    assert _parse_jsonl(client.get("/jsonl").text) == [{"extra": 1}]
    assert _parse_sse_data(client.get("/sse").text) == [{"extra": 2}]

    paths = app.openapi()["paths"]
    assert paths["/jsonl"]["get"]["responses"]["200"]["content"][
        "application/jsonl"
    ] == {"itemSchema": {}}
    assert (
        "contentSchema"
        not in paths["/sse"]["get"]["responses"]["200"]["content"]["text/event-stream"][
            "itemSchema"
        ]["properties"]["data"]
    )


@pytest.mark.parametrize(
    "model",
    [
        ServerSentEvent,
        AsyncIterable[ServerSentEvent],
        Annotated[ServerSentEvent, "raw sse"],
    ],
)
def test_sse_explicit_server_sent_event_response_model_skips_item_field(model):
    app = FastAPI()

    @app.get("/events", response_class=EventSourceResponse, response_model=model)
    async def events():
        yield ServerSentEvent(data="hello", event="greeting", id="1")

    response = TestClient(app).get("/events")
    assert response.status_code == 200
    assert 'data: "hello"\n' in response.text
    assert "event: greeting\n" in response.text
    assert (
        "contentSchema"
        not in app.openapi()["paths"]["/events"]["get"]["responses"]["200"]["content"][
            "text/event-stream"
        ]["itemSchema"]["properties"]["data"]
    )


@pytest.mark.parametrize("annotation", [Iterable, Generator])
def test_explicit_bare_iterable_or_generator_uses_jsonable_encoder(annotation):
    app = FastAPI()

    @app.get("/prices", response_model=annotation)
    def prices():
        yield Decimal("12.34")

    assert TestClient(app).get("/prices").content == b"12.34\n"


def test_explicit_response_model_validation_error():
    app = FastAPI()

    @app.get("/jsonl", response_model=ItemPublic)
    async def jsonl():
        yield {"optional": "missing name"}

    @app.get("/sse", response_class=EventSourceResponse, response_model=ItemPublic)
    async def sse():
        yield {"optional": "missing name"}

    client = TestClient(app)
    with pytest.raises(ResponseValidationError):
        client.get("/jsonl")
    with pytest.RaisesGroup(ResponseValidationError):
        client.get("/sse")


def test_explicit_response_model_on_included_routers():
    app = FastAPI()
    child = APIRouter()

    @child.get(
        "/items",
        response_model=ItemPublic,
        response_model_exclude_none=True,
    )
    async def stream_items():
        yield ItemInternal(name="a", secret="s3cr3t")

    parent_sse = APIRouter(default_response_class=EventSourceResponse)
    parent_sse.include_router(child, prefix="/sse")
    app.include_router(child, prefix="/jsonl")
    app.include_router(parent_sse)

    client = TestClient(app)
    assert _parse_jsonl(client.get("/jsonl/items").text) == [{"name": "a"}]
    assert _parse_sse_data(client.get("/sse/items").text) == [{"name": "a"}]

    paths = app.openapi()["paths"]
    assert paths["/jsonl/items"]["get"]["responses"]["200"]["content"][
        "application/jsonl"
    ]["itemSchema"] == {"$ref": "#/components/schemas/ItemPublic"}
    assert paths["/sse/items"]["get"]["responses"]["200"]["content"][
        "text/event-stream"
    ]["itemSchema"]["properties"]["data"]["contentSchema"] == {
        "$ref": "#/components/schemas/ItemPublic"
    }


def test_explicit_response_model_disallowed_for_204():
    app = FastAPI()

    with pytest.raises(AssertionError, match="must not have a response body"):

        @app.get("/jsonl", status_code=204, response_model=ItemPublic)
        async def jsonl():
            yield ItemInternal(name="a", secret="s3cr3t")

    with pytest.raises(AssertionError, match="must not have a response body"):

        @app.get(
            "/sse",
            status_code=204,
            response_class=EventSourceResponse,
            response_model=ItemPublic,
        )
        async def sse():
            yield ItemInternal(name="a", secret="s3cr3t")


def test_raw_streaming_response_ignores_stream_item_model():
    app = FastAPI()

    @app.get(
        "/raw",
        response_class=StreamingResponse,
        response_model=ItemPublic,
    )
    async def raw():
        yield b"hello "
        yield b"world"

    response = TestClient(app).get("/raw")
    assert response.status_code == 200
    assert response.content == b"hello world"
