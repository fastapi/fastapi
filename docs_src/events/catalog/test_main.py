import sqlite3

from fastapi.testclient import TestClient

from .main import app, get_connection


def test_read_item():
    with TestClient(app) as client:
        response = client.get("/items/1")
        assert response.status_code == 200
        assert response.json() == {"name": "Coffee"}


def test_read_item_with_override():
    def get_test_connection():
        connection = sqlite3.connect(":memory:", check_same_thread=False)
        try:
            connection.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT)")
            connection.execute("INSERT INTO items VALUES (1, 'Cocoa')")
            yield connection
        finally:
            connection.close()

    app.dependency_overrides[get_connection] = get_test_connection
    try:
        with TestClient(app) as client:
            response = client.get("/items/1")
            assert response.status_code == 200
            assert response.json() == {"name": "Cocoa"}
    finally:
        del app.dependency_overrides[get_connection]
