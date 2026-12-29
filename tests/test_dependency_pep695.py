from typing import Annotated

from annotated_doc import Doc
from fastapi import Depends, FastAPI, Query
from fastapi.testclient import TestClient
from pydantic import PositiveInt
from typing_extensions import TypeAliasType


async def some_value() -> int:
    return 123


DependedValue = TypeAliasType(
    "DependedValue", Annotated[int, Depends(some_value)], type_params=()
)


def test_pep695_type_dependencies():
    app = FastAPI()

    @app.get("/")
    async def get_with_dep(value: DependedValue) -> str:  # noqa
        return f"value: {value}"

    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    assert response.text == '"value: 123"'


def test_wrapped_dependency_alias():
    app = FastAPI()
    Alias = TypeAliasType("Alias", DependedValue)

    @app.get("/")
    def read(value: Annotated[Alias, Doc("The injected value")]):
        return value

    client = TestClient(app)
    assert client.get("/?value=456").json() == 123
    assert "parameters" not in app.openapi()["paths"]["/"]["get"]


def test_outer_query_overrides_dependency_alias():
    app = FastAPI()

    @app.get("/")
    def read(value: Annotated[DependedValue, Query(alias="q")]):
        return value

    assert TestClient(app).get("/?q=456").json() == 456


def test_wrapped_non_dependency_alias_keeps_schema_reference():
    app = FastAPI()
    ItemId = TypeAliasType("ItemId", PositiveInt)

    @app.get("/")
    def read(value: Annotated[ItemId, Doc("Item ID")] = Query()):
        return value

    client = TestClient(app)
    assert client.get("/?value=1").json() == 1
    assert client.get("/?value=0").status_code == 422
    (param,) = app.openapi()["paths"]["/"]["get"]["parameters"]
    assert param["schema"]["$ref"] == "#/components/schemas/ItemId"
