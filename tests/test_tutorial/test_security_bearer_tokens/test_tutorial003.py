import importlib

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(
    name="client",
    params=[
        "tutorial003",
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


def test_admin_as_alice(client: TestClient):
    response = client.get("/admin", headers={"Authorization": "Bearer secret-token"})
    assert response.status_code == 200, response.text
    assert response.json() == {"message": "Welcome, admin"}


def test_admin_as_bob(client: TestClient):
    response = client.get("/admin", headers={"Authorization": "Bearer other-token"})
    assert response.status_code == 403, response.text
    assert response.json() == {"detail": "Not enough permissions"}


def test_admin_invalid_token(client: TestClient):
    response = client.get("/admin", headers={"Authorization": "Bearer wrong-token"})
    assert response.status_code == 401, response.text
    assert response.json() == {"detail": "Invalid token"}
