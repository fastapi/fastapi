import importlib

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(
    name="client",
    params=[
        "tutorial004",
    ],
)
def get_client(request: pytest.FixtureRequest):
    mod = importlib.import_module(f"docs_src.security_bearer_tokens.{request.param}")
    client = TestClient(mod.app)
    return client


def test_read_current_user(client: TestClient):
    response = client.get("/users/me", headers={"X-API-Key": "secret-api-key"})
    assert response.status_code == 200, response.text
    assert response.json() == {"username": "alice"}


def test_missing_api_key(client: TestClient):
    response = client.get("/users/me")
    assert response.status_code == 401, response.text
    assert response.json() == {"detail": "Missing API key"}
    assert response.headers["www-authenticate"] == "APIKey"


def test_invalid_api_key(client: TestClient):
    response = client.get("/users/me", headers={"X-API-Key": "wrong-api-key"})
    assert response.status_code == 401, response.text
    assert response.json() == {"detail": "Invalid API key"}
    assert response.headers["www-authenticate"] == "APIKey"


def test_openapi_schema(client: TestClient):
    response = client.get("/openapi.json")
    assert response.status_code == 200, response.text
    schema = response.json()
    assert schema["components"]["securitySchemes"]["APIKeyHeader"] == {
        "type": "apiKey",
        "in": "header",
        "name": "X-API-Key",
    }
