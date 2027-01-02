import json
import typing
from collections import abc
from collections.abc import Callable
from decimal import Decimal
from types import GenericAlias, SimpleNamespace
from typing import Annotated, Any, AsyncIterable, Generator, Iterable  # noqa: UP035
from unittest.mock import Mock, PropertyMock

import pytest
from fastapi import APIRouter, FastAPI
from fastapi.dependencies.utils import get_stream_item_type
from fastapi.responses import EventSourceResponse
from fastapi.sse import ServerSentEvent
from fastapi.testclient import TestClient
from pydantic import BaseModel, PlainSerializer
from typing_extensions import ParamSpec, TypeAliasType, TypeVar, TypeVarTuple, Unpack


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


T = TypeVar("T")
U = TypeVar("U")
Tag = TypeVar("Tag")
Ts = TypeVarTuple("Ts")
P = ParamSpec("P")
PriceIterator = TypeAliasType("PriceIterator", abc.Iterator[Decimal])
PriceIterable = TypeAliasType("PriceIterable", abc.Iterable[Decimal])
PriceGenerator = TypeAliasType("PriceGenerator", abc.Generator[Decimal, None, None])
GenericIterator = TypeAliasType("GenericIterator", abc.Iterator[T], type_params=(T,))
GenericIterable = TypeAliasType("GenericIterable", abc.Iterable[T], type_params=(T,))
GenericGenerator = TypeAliasType(
    "GenericGenerator", abc.Generator[T, None, None], type_params=(T,)
)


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
        (GenericIterator[Decimal], b'"12.34"\n'),
        (GenericIterable[Decimal], b"12.34\n"),
        (GenericGenerator[Decimal], b"12.34\n"),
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
ItemIdDefault = TypeVar("ItemIdDefault", default=ItemId)
SendDefault = TypeVar("SendDefault", default=None)
TsDefault = TypeVarTuple("TsDefault", default=Unpack[tuple[int, str]])
ItemStream = TypeAliasType("ItemStream", abc.AsyncIterable[ItemId])
ItemIterator = TypeAliasType("ItemIterator", abc.AsyncIterator[ItemId])
ItemGenerator = TypeAliasType(
    "ItemGenerator", Annotated[abc.AsyncGenerator[ItemId, None], "item IDs"]
)
GenericAsyncStream = TypeAliasType(
    "GenericAsyncStream", abc.AsyncIterable[T], type_params=(T,)
)
GenericAsyncIterator = TypeAliasType(
    "GenericAsyncIterator", abc.AsyncIterator[T], type_params=(T,)
)
GenericAsyncGenerator = TypeAliasType(
    "GenericAsyncGenerator",
    Annotated[abc.AsyncGenerator[T, None], "item IDs"],
    type_params=(T,),
)
ChainedAsyncStream = TypeAliasType(
    "ChainedAsyncStream", GenericAsyncStream[T], type_params=(T,)
)
SwappedAsyncGenerator = TypeAliasType(
    "SwappedAsyncGenerator", abc.AsyncGenerator[U, T], type_params=(T, U)
)
IdentityStream = TypeAliasType("IdentityStream", T, type_params=(T,))
ConstItemStream = TypeAliasType(
    "ConstItemStream", abc.AsyncIterable[ItemId], type_params=(T,)
)
DefaultItemStream = TypeAliasType(
    "DefaultItemStream", abc.AsyncIterable[ItemIdDefault], type_params=(ItemIdDefault,)
)
DefaultGen = TypeAliasType(
    "DefaultGen", abc.AsyncGenerator[T, SendDefault], type_params=(T, SendDefault)
)
SwappedDefaultGenerator = TypeAliasType(
    "SwappedDefaultGenerator",
    abc.AsyncGenerator[ItemIdDefault, T],
    type_params=(T, ItemIdDefault),
)
UnhashableMetaStream = TypeAliasType(
    "UnhashableMetaStream",
    Annotated[abc.AsyncIterable[T], {"kind": "stream"}],
    type_params=(T,),
)
ListStream = TypeAliasType("ListStream", abc.AsyncIterable[list[T]], type_params=(T,))
DictStream = TypeAliasType(
    "DictStream", abc.AsyncIterable[dict[str, T]], type_params=(T,)
)
OptionalStream = TypeAliasType(
    "OptionalStream", abc.AsyncIterable[T | None], type_params=(T,)
)
TupleStream = TypeAliasType(
    "TupleStream", abc.AsyncIterable[tuple[*Ts]], type_params=(Ts,)
)
DefaultTupleStream = TypeAliasType(
    "DefaultTupleStream",
    abc.AsyncIterable[tuple[*TsDefault]],
    type_params=(TsDefault,),
)
TaggedTupleSwapped = TypeAliasType(
    "TaggedTupleSwapped",
    abc.AsyncIterable[tuple[tuple[*Ts], Tag]],
    type_params=(Tag, Ts),
)
TrailingTag = TypeAliasType(
    "TrailingTag",
    abc.AsyncIterable[tuple[Tag, tuple[*Ts]]],
    type_params=(Ts, Tag),
)
ParamSpecStream = TypeAliasType(
    "ParamSpecStream", abc.AsyncIterable[Callable[P, T]], type_params=(P, T)
)
ParamSpecGenerator = TypeAliasType(
    "ParamSpecGenerator",
    abc.AsyncGenerator[T, Callable[P, None]],
    type_params=(P, T),
)


@pytest.mark.parametrize(
    "annotation",
    [
        Annotated[abc.AsyncIterator[ItemId], "item IDs"],
        ItemStream,
        Annotated[ItemIterator, "item IDs"],
        ItemGenerator,
        GenericAsyncStream[ItemId],
        Annotated[GenericAsyncStream[ItemId], "item IDs"],
        GenericAsyncIterator[ItemId],
        GenericAsyncGenerator[ItemId],
        ChainedAsyncStream[ItemId],
        SwappedAsyncGenerator[None, ItemId],
        IdentityStream[abc.AsyncIterable[ItemId]],
        IdentityStream[IdentityStream[abc.AsyncIterable[ItemId]]],
        ConstItemStream[str],
        DefaultItemStream,
        DefaultGen[ItemId],
        SwappedDefaultGenerator[None],
        UnhashableMetaStream[ItemId],
        ParamSpecGenerator[[int], ItemId],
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


@pytest.mark.parametrize(
    ("annotation", "yielded", "expected"),
    [
        (ListStream[ItemId], [1, 2], ["1", "2"]),
        (DictStream[ItemId], {"a": 1}, {"a": "1"}),
        (OptionalStream[ItemId], None, None),
        (OptionalStream[ItemId], 1, "1"),
        (DefaultGen[Item], Item(name="foo"), {"name": "foo", "optional": None}),
        (TupleStream[()], (), []),
        (TupleStream[int, str], (1, "a"), [1, "a"]),
        (DefaultTupleStream, (1, "a"), [1, "a"]),
        (TaggedTupleSwapped[str, int, float], ((1, 2.5), "tag"), [[1, 2.5], "tag"]),
        (TaggedTupleSwapped[str], ((), "tag"), [[], "tag"]),
        (TrailingTag[int, float, str], ("tag", (1, 2.5)), ["tag", [1, 2.5]]),
        (TrailingTag[str], ("tag", ()), ["tag", []]),
        (
            IdentityStream[IdentityStream[abc.AsyncIterable[Item]]],
            Item(name="nested"),
            {"name": "nested", "optional": None},
        ),
    ],
)
def test_generic_stream_alias_containers_and_variadics(annotation, yielded, expected):
    app = FastAPI()

    @app.get("/items")
    async def stream_items() -> annotation:
        yield yielded

    response = TestClient(app).get("/items")
    assert response.status_code == 200
    assert response.json() == expected


def test_generic_stream_alias_paramspec_and_recursive_guards():
    assert (
        get_stream_item_type(ParamSpecStream[[int, str], Item])
        == Callable[[int, str], Item]
    )
    assert get_stream_item_type(ParamSpecStream[..., Item]) == Callable[..., Item]

    # Lazy recursive `type` aliases require Python 3.12+ syntax, and
    # `typing.TypeAliasType.__value__` is read-only (re-exported by
    # `typing_extensions` on Python 3.15+).
    loop = Mock(spec=TypeAliasType)
    loop.__type_params__ = ()
    loop.__value__ = loop
    assert get_stream_item_type(loop) is None

    generic_loop = Mock(spec=TypeAliasType)
    generic_loop.__type_params__ = (T,)
    generic_loop.__value__ = GenericAlias(generic_loop, (T,))
    assert get_stream_item_type(GenericAlias(generic_loop, (int,))) is None

    mut_a = Mock(spec=TypeAliasType)
    mut_b = Mock(spec=TypeAliasType)
    mut_a.__type_params__ = (T,)
    mut_b.__type_params__ = (T,)
    mut_a.__value__ = GenericAlias(mut_b, (T,))
    mut_b.__value__ = GenericAlias(mut_a, (T,))
    assert get_stream_item_type(GenericAlias(mut_a, (int,))) is None

    growing_loop = Mock(spec=TypeAliasType)
    growing_loop.__type_params__ = (T,)
    growing_loop.__value__ = GenericAlias(growing_loop, (list[T],))
    assert get_stream_item_type(GenericAlias(growing_loop, (int,))) is None

    # Lazy recursive TypeVar defaults require Python 3.13 syntax.
    self_default = Mock(__class__=typing.TypeVar, has_default=lambda: True)
    self_id = Mock(spec=TypeAliasType)
    self_id.__type_params__ = (T, self_default)
    self_id.__value__ = self_default
    self_default.__default__ = GenericAlias(self_id, (int,))
    assert get_stream_item_type(GenericAlias(self_id, (int,))) is None

    mut_default_a = Mock(__class__=typing.TypeVar, has_default=lambda: True)
    mut_default_b = Mock(__class__=typing.TypeVar, has_default=lambda: True)
    mut_id_a = Mock(spec=TypeAliasType)
    mut_id_b = Mock(spec=TypeAliasType)
    mut_id_a.__type_params__ = (T, mut_default_a)
    mut_id_a.__value__ = mut_default_a
    mut_id_b.__type_params__ = (T, mut_default_b)
    mut_id_b.__value__ = mut_default_b
    mut_default_a.__default__ = GenericAlias(mut_id_b, (int,))
    mut_default_b.__default__ = GenericAlias(mut_id_a, (int,))
    assert get_stream_item_type(GenericAlias(mut_id_a, (int,))) is None


def test_generic_stream_alias_unparameterized_and_sse_event():
    NonStreamAlias = TypeAliasType("NonStreamAlias", list[T], type_params=(T,))
    assert get_stream_item_type(NonStreamAlias[int]) is None
    assert get_stream_item_type(GenericAsyncStream) is T

    app = FastAPI()

    @app.get("/items")
    async def stream_items() -> GenericAsyncStream[Item]:
        yield Item(name="foo")

    @app.get("/events", response_class=EventSourceResponse)
    async def stream_events() -> GenericAsyncStream[ServerSentEvent]:
        yield ServerSentEvent(data={"ok": True}, event="ping")

    client = TestClient(app)
    assert client.get("/items").json() == {"name": "foo", "optional": None}
    assert client.get("/events").content == b'event: ping\ndata: {"ok": true}\n\n'
    paths = app.openapi()["paths"]
    assert paths["/items"]["get"]["responses"]["200"]["content"][
        "application/jsonl"
    ] == {"itemSchema": {"$ref": "#/components/schemas/Item"}}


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
