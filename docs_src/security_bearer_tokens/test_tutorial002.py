from fastapi.testclient import TestClient

from .tutorial002 import app

client = TestClient(app)


def test_accepted_and_rejected_token():
    response = client.get("/users/me", headers={"Authorization": "Bearer secret-token"})
    assert response.status_code == 200
    assert response.json() == {"username": "alice"}

    response = client.get("/users/me", headers={"Authorization": "Bearer wrong-token"})
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"

    response = client.get("/users/me")
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"
