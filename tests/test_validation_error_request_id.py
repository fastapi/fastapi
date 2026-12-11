import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient


def test_validation_error_generates_request_id():
    app = FastAPI()

    @app.get("/items/{item_id}")
    def read_item(item_id: int):
        return {"item_id": item_id}

    client = TestClient(app)
    response = client.get("/items/not-an-int")
    assert response.status_code == 422
    assert "x-request-id" in response.headers
    parsed = uuid.UUID(response.headers["x-request-id"])
    assert str(parsed) == response.headers["x-request-id"]

    second = client.get("/items/not-an-int")
    assert second.headers["x-request-id"] != response.headers["x-request-id"]


def test_custom_request_id_header_case_is_normalized():
    app = FastAPI()

    @app.get("/custom")
    def custom_validation_error():
        raise RequestValidationError(
            errors=[{"loc": ("query", "q"), "msg": "invalid", "type": "value_error"}],
            headers={"x-request-id": "from-exception"},
        )

    client = TestClient(app)
    response = client.get("/custom", headers={"X-Request-ID": "req-abc"})
    assert response.status_code == 422
    assert response.headers.get_list("x-request-id") == ["req-abc"]


def test_validation_error_echoes_incoming_request_id():
    app = FastAPI()

    @app.get("/items/{item_id}")
    def read_item(item_id: int):
        return {"item_id": item_id}

    client = TestClient(app)
    response = client.get(
        "/items/not-an-int", headers={"X-Request-ID": "req-12345"}
    )
    assert response.status_code == 422
    assert response.headers["x-request-id"] == "req-12345"


def test_validation_error_preserves_custom_exception_headers():
    app = FastAPI()

    @app.get("/custom")
    def custom_validation_error():
        raise RequestValidationError(
            errors=[{"loc": ("query", "q"), "msg": "invalid", "type": "value_error"}],
            headers={"X-Custom-Error": "yes"},
        )

    client = TestClient(app)
    response = client.get("/custom", headers={"X-Request-ID": "req-999"})
    assert response.status_code == 422
    assert response.headers["x-custom-error"] == "yes"
    assert response.headers["x-request-id"] == "req-999"


def test_custom_validation_exception_handler_override():
    app = FastAPI()

    @app.exception_handler(RequestValidationError)
    async def custom_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(status_code=400, content={"custom": True})

    @app.get("/items/{item_id}")
    def read_item(item_id: int):
        return {"item_id": item_id}

    client = TestClient(app)
    response = client.get("/items/not-an-int")
    assert response.status_code == 400
    assert response.json() == {"custom": True}
    assert "x-request-id" not in response.headers
