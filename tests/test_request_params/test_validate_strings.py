from datetime import datetime
from typing import Annotated
from uuid import UUID

from fastapi import FastAPI, Path, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel


def test_path_and_query_strings():
    app = FastAPI()

    @app.get("/{key}")
    def read(
        key: UUID | str,
        count: Annotated[int | str, Query(validate_default=True)] = "1",
    ):
        return [type(key).__name__, count]

    client = TestClient(app)
    assert client.get("/12345678-1234-5678-1234-567812345678?count=1").json() == [
        "UUID",
        1,
    ]
    assert client.get("/other?count=all").json() == ["str", "all"]
    assert client.get("/other").json() == ["str", "1"]


def test_strict_datetime():
    app = FastAPI()

    @app.get("/{when}")
    def read(when: Annotated[datetime, Path(strict=True)]):
        return when

    client = TestClient(app)
    assert client.get("/2024-01-01T10:11:12").json() == "2024-01-01T10:11:12"
    response = client.get("/2024-01-01")
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["path", "when"]


def test_query_lists_and_models_use_python_validation():
    app = FastAPI()

    class Filters(BaseModel):
        limit: int | str

    @app.get("/")
    def read(
        ids: Annotated[list[int | str], Query()],
        filters: Annotated[Filters, Query()],
    ):
        return [ids, filters.limit]

    client = TestClient(app)
    assert client.get("/?ids=1&ids=2&limit=3").json() == [["1", "2"], "3"]
