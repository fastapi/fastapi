import importlib

import pytest
from fastapi import Depends
from fastapi.testclient import TestClient

pytest.importorskip("httpx2")


@pytest.mark.parametrize("module_name", ["main", "main_non_an"])
def test_client_lifespan(module_name):
    mod = importlib.import_module(f"docs_src.events.github.{module_name}")
    clients = []

    async def track_client(github=Depends(mod.github_client, scope="lifespan")):
        assert not github.is_closed
        clients.append(github)
        return {"tag_name": "1.2.3", "body": "Release notes."}

    mod.app.dependency_overrides[mod.get_latest_release] = track_client
    try:
        with TestClient(mod.app) as client:
            assert client.get("/version").json() == {"version": "1.2.3"}
            assert client.get("/release-notes").text == "Release notes."
    finally:
        del mod.app.dependency_overrides[mod.get_latest_release]

    first, second = clients
    assert first is second
    assert first.is_closed


def test_documented_example():
    from docs_src.events.github.test_main import test_release

    test_release()


def test_non_annotated_example():
    from docs_src.events.github.main_non_an import app, github_client
    from docs_src.events.github.test_main import override_github_client

    app.dependency_overrides[github_client] = override_github_client
    try:
        with TestClient(app) as client:
            assert client.get("/version").json() == {"version": "1.2.3"}
            assert client.get("/release-notes").text == "Added CSV export."
    finally:
        del app.dependency_overrides[github_client]
