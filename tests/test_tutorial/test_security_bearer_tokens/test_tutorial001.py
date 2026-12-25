import importlib

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(
    name="client",
    params=[
        "tutorial001",
    ],
)
def get_client(request: pytest.FixtureRequest):
    mod = importlib.import_module(f"docs_src.security_bearer_tokens.{request.param}")
    client = TestClient(mod.app)
    return client


def test_extract_token(client: TestClient):
    response = client.get("/users/me", headers={"Authorization": "Bearer any-token"})
    assert response.status_code == 200, response.text
    assert response.json() == {"token": "any-token"}


def test_extract_token_lowercase_scheme(client: TestClient):
    response = client.get("/users/me", headers={"Authorization": "bearer any-token"})
    assert response.status_code == 200, response.text
    assert response.json() == {"token": "any-token"}


def test_missing_token(client: TestClient):
    response = client.get("/users/me")
    assert response.status_code == 401, response.text
    assert response.json() == {"detail": "Not authenticated"}
    assert response.headers["www-authenticate"] == "Bearer"


def test_wrong_scheme(client: TestClient):
    response = client.get("/users/me", headers={"Authorization": "Basic dXNlcjpwYXNz"})
    assert response.status_code == 401, response.text
    assert response.headers["www-authenticate"] == "Bearer"
