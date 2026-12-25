import importlib

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(
    name="client",
    params=[
        "tutorial002",
    ],
)
def get_client(request: pytest.FixtureRequest):
    mod = importlib.import_module(f"docs_src.security_bearer_tokens.{request.param}")
    client = TestClient(mod.app)
    return client


def test_read_current_user(client: TestClient):
    response = client.get("/users/me", headers={"Authorization": "Bearer secret-token"})
    assert response.status_code == 200, response.text
    assert response.json() == {"username": "alice"}


def test_invalid_token(client: TestClient):
    response = client.get("/users/me", headers={"Authorization": "Bearer wrong-token"})
    assert response.status_code == 401, response.text
    assert response.json() == {"detail": "Invalid token"}
    assert response.headers["www-authenticate"] == "Bearer"


def test_missing_token(client: TestClient):
    response = client.get("/users/me")
    assert response.status_code == 401, response.text
    assert response.json() == {"detail": "Not authenticated"}
    assert response.headers["www-authenticate"] == "Bearer"


def test_openapi_schema(client: TestClient):
    response = client.get("/openapi.json")
    assert response.status_code == 200, response.text
    schema = response.json()
    assert schema["components"]["securitySchemes"]["HTTPBearer"] == {
        "type": "http",
        "scheme": "bearer",
    }
