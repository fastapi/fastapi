from typing import Annotated, TypeVar

import pytest
from fastapi import FastAPI, File, Form, Query, UploadFile
from fastapi.testclient import TestClient
from pydantic import BaseModel, BeforeValidator, Json, field_validator, model_validator
from typing_extensions import TypeAliasType

Tags = TypeAliasType("Tags", list[str])
T = TypeVar("T")
Items = TypeAliasType("Items", list[T], type_params=(T,))


@pytest.mark.parametrize(
    "annotation",
    [
        Tags,
        Items[str],
        Annotated[Tags, BeforeValidator(sorted, json_schema_input_type=list[str])],
    ],
)
def test_query_list_type_alias(annotation):
    app = FastAPI()

    @app.get("/")
    def read(tags: Annotated[annotation, Query()]):
        return tags

    client = TestClient(app)
    assert client.get("/?tags=a&tags=b").json() == ["a", "b"]


def test_list_type_alias_with_string_input():
    app = FastAPI()

    def split(value: str) -> list[str]:
        return value.split(",")

    Csv = TypeAliasType(
        "Csv", Annotated[list[str], BeforeValidator(split, json_schema_input_type=str)]
    )

    @app.get("/")
    def read(
        inner: Annotated[Csv, Query()],
        outer: Annotated[Tags, BeforeValidator(split), Query()],
    ):
        return [inner, outer]

    client = TestClient(app)
    assert client.get("/?inner=a,b&outer=c,d").json() == [["a", "b"], ["c", "d"]]


@pytest.mark.parametrize("field_name", ["tags", "*"])
def test_model_list_type_alias_with_field_validator(field_name):
    app = FastAPI()

    class Item(BaseModel):
        tags: Tags

        @field_validator(field_name, mode="before", json_schema_input_type=str)
        @classmethod
        def split_tags(cls, value: str) -> list[str]:
            return value.split(",")

    @app.post("/")
    def read(query: Annotated[Item, Query()], form: Annotated[Item, Form()]):
        return [query.tags, form.tags]

    client = TestClient(app)
    response = client.post("/?tags=a,b", data={"tags": "c,d"})
    assert response.json() == [["a", "b"], ["c", "d"]]


def test_model_validator_receives_lists_for_plain_and_aliased_fields():
    app = FastAPI()
    inputs = []

    class Item(BaseModel):
        plain: list[str]
        aliased: Tags

        @model_validator(mode="before")
        @classmethod
        def inspect_input(cls, data):
            inputs.append(data.copy())
            return data

    @app.get("/")
    def read(item: Annotated[Item, Query()]):
        return item

    client = TestClient(app)
    response = client.get("/?plain=a,b&aliased=a,b")
    assert inputs == [{"plain": ["a,b"], "aliased": ["a,b"]}]
    assert response.status_code == 200


def test_mixed_union_preserves_query_value_shape():
    app = FastAPI()
    Value = TypeAliasType("Value", str | list[str])

    @app.get("/")
    def read(
        named: Annotated[Value, Query()],
        mixed: Annotated[str | Tags, Query()],
        plain: Annotated[str | list[str], Query()],
    ):
        return [named, mixed, plain]

    client = TestClient(app)
    assert client.get("/?named=a&mixed=b&plain=c").json() == ["a", "b", ["c"]]


def test_form_model_list_type_alias():
    app = FastAPI()

    class Item(BaseModel):
        tags: Tags | None = None

    @app.post("/")
    def create(item: Annotated[Item, Form()]):
        return item

    client = TestClient(app)
    assert client.post("/", data={"tags": ["a", "b"]}).json() == {"tags": ["a", "b"]}
    assert client.post("/").json() == {"tags": None}


def test_json_list_type_alias():
    app = FastAPI()
    JsonTags = TypeAliasType("JsonTags", Json[list[str]])

    @app.get("/")
    def read(tags: Annotated[JsonTags, Query()]):
        return tags

    client = TestClient(app)
    assert client.get("/", params={"tags": '["a", "b"]'}).json() == ["a", "b"]


def test_empty_json_input_does_not_use_list_alias_default():
    app = FastAPI()

    @app.get("/")
    def read(tags: Annotated[Json[Tags], Query(default_factory=list)]):
        return tags

    client = TestClient(app)
    assert client.get("/").json() == []
    assert client.get("/?tags=").status_code == 422


def test_upload_file_list_type_alias():
    app = FastAPI()
    Files = TypeAliasType("Files", list[UploadFile])

    @app.post("/")
    def upload(files: Annotated[Files, File()]):
        return [file.filename for file in files]

    client = TestClient(app)
    files = [("files", ("a.txt", b"a")), ("files", ("b.txt", b"b"))]
    assert client.post("/", files=files).json() == ["a.txt", "b.txt"]
