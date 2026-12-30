from typing import Annotated, TypeVar

import pytest
from fastapi import FastAPI, File, Form, Query, UploadFile
from fastapi.testclient import TestClient
from pydantic import BaseModel, BeforeValidator, Json, field_validator, model_validator
from typing_extensions import TypeAliasType

Tags = TypeAliasType("Tags", list[str])
SortedTags = TypeAliasType("SortedTags", Annotated[list[str], BeforeValidator(sorted)])
T = TypeVar("T")
Items = TypeAliasType("Items", list[T], type_params=(T,))


@pytest.mark.parametrize("annotation", [Tags, Items[str], SortedTags])
def test_query_list_type_alias(annotation):
    app = FastAPI()

    @app.get("/")
    def read(tags: Annotated[annotation, Query()]):
        return tags

    client = TestClient(app)
    assert client.get("/?tags=a&tags=b").json() == ["a", "b"]


def test_list_alias_validators_receive_repeated_values():
    app = FastAPI()

    def ensure_list(value):
        return [value] if isinstance(value, str) else value

    class Item(BaseModel):
        plain: list[str]
        aliased: Tags
        annotated: Annotated[Tags, BeforeValidator(ensure_list)]

        @field_validator("plain", "aliased", mode="before")
        @classmethod
        def normalize(cls, value):
            return ensure_list(value)

    @app.post("/")
    def read(query: Annotated[Item, Query()], form: Annotated[Item, Form()]):
        return [query, form]

    client = TestClient(app)
    data = {"plain": ["a", "b"], "aliased": ["a", "b"], "annotated": ["a", "b"]}
    response = client.post("/", params=data, data=data)
    assert response.json() == [data, data]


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
