import importlib
import sqlite3

import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize("module_name", ["tutorial008f", "tutorial008f_non_an"])
def test_lifespan_connection(module_name, monkeypatch):
    mod = importlib.import_module(f"docs_src.dependencies.{module_name}")
    connections = []
    connect = sqlite3.connect

    def track_connection(*args, **kwargs):
        connection = connect(*args, **kwargs)
        connections.append(connection)
        return connection

    monkeypatch.setattr(mod.sqlite3, "connect", track_connection)
    with TestClient(mod.app) as client:
        (connection,) = connections
        assert client.get("/items/1").json() == {"name": "Coffee"}
        assert client.get("/items/2").json() == {"name": "Tea"}
        response = client.get("/items/3")
        assert response.status_code == 404
        assert response.json() == {"detail": "Item not found"}

    assert connections == [connection]
    with pytest.raises(sqlite3.ProgrammingError, match="closed"):
        connection.execute("SELECT 1")
