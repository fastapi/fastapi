import importlib
import sqlite3
from contextlib import contextmanager

import pytest
from fastapi import Depends
from fastapi.testclient import TestClient

from docs_src.events.catalog import test_main


@pytest.mark.parametrize("module_name", ["main", "main_non_an"])
def test_lifespan_connection(module_name):
    mod = importlib.import_module(f"docs_src.events.catalog.{module_name}")
    connections = []

    def track_connection(settings=Depends(mod.get_settings, scope="lifespan")):
        with contextmanager(mod.get_connection)(settings) as connection:
            connections.append(connection)
            yield connection

    mod.app.dependency_overrides[mod.get_connection] = track_connection
    try:
        with TestClient(mod.app) as client:
            (connection,) = connections
            assert client.get("/items/1").json() == {"name": "Coffee"}
            assert client.get("/items/2").json() == {"name": "Tea"}
            response = client.get("/items/3")
            assert response.status_code == 404
            assert response.json() == {"detail": "Item not found"}
    finally:
        del mod.app.dependency_overrides[mod.get_connection]

    assert connections == [connection]
    with pytest.raises(sqlite3.ProgrammingError, match="closed"):
        connection.execute("SELECT 1")


def test_catalog_examples():
    test_main.test_read_item_with_override()
    test_main.test_read_item()
