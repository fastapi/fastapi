import importlib

import pytest
from fastapi.testclient import TestClient

httpx2 = pytest.importorskip("httpx2")


@pytest.mark.parametrize("module_name", ["tutorial010b", "tutorial010b_non_an"])
def test_release_uses_one_client_per_lifespan(module_name, monkeypatch):
    example = importlib.import_module(f"docs_src.dependencies.{module_name}")
    clients = []

    def github_response(request):
        assert request.method == "GET"
        assert (
            str(request.url)
            == "https://api.github.com/repos/fastapi/fastapi/releases/latest"
        )
        return httpx2.Response(200, json={"tag_name": "1.2.3"})

    def make_client(*, base_url):
        client = httpx2.AsyncClient(
            base_url=base_url, transport=httpx2.MockTransport(github_response)
        )
        clients.append(client)
        return client

    monkeypatch.setattr(example, "AsyncClient", make_client)
    with TestClient(example.app) as client:
        (github,) = clients
        for _ in range(2):
            response = client.get("/release")
            assert response.status_code == 200, response.text
            assert response.json() == "1.2.3"
        assert clients == [github]
        assert not github.is_closed
    assert github.is_closed
