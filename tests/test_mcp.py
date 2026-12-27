import sys
from contextlib import asynccontextmanager

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

# The test matrix also runs without HTTPX2, with Pydantic 2.9, and without FastMCP.
pytest.importorskip("httpx2")
pytest.importorskip("pydantic", minversion="2.12")
pytest.importorskip("fastmcp")


def test_missing_fastmcp(monkeypatch):
    monkeypatch.setitem(sys.modules, "fastmcp", None)
    app = FastAPI()
    with pytest.raises(RuntimeError, match=r"fastapi\[mcp\]"):
        app.mcp()


@pytest.mark.anyio
@pytest.mark.parametrize("anyio_backend", ["asyncio"])
async def test_mcp_tools(anyio_backend):
    from fastmcp import FastMCP
    from fastmcp.utilities.asgi_transport import run_asgi_lifespan
    from fastmcp.utilities.tests import ASGIServer

    app = FastAPI(title="Calculator", version="1.2.3")
    mcp = app.mcp()
    assert isinstance(mcp, FastMCP)
    assert mcp.name == app.title
    assert mcp.version == app.version

    @mcp.tool
    def add(a: int, b: int) -> int:
        return a + b

    assistant = app.mcp("/assistant")

    @assistant.tool
    async def fail() -> None:
        raise ValueError("private detail")

    def mcp_client(path):
        url = f"http://localhost{path}"
        return ASGIServer(url=url, app=app, transport_type="http").client()

    async with (
        run_asgi_lifespan(app),
        mcp_client("/mcp") as client,
        mcp_client("/assistant") as assistant_client,
    ):
        assert [tool.name for tool in await client.list_tools()] == ["add"]
        assert (await client.call_tool("add", {"a": 2, "b": 3})).data == 5
        assert [tool.name for tool in await assistant_client.list_tools()] == ["fail"]
        result = await assistant_client.call_tool("fail", raise_on_error=False)
        assert result.is_error
        assert "private detail" not in str(result.content)


def test_mcp_preserves_request_app_in_middleware():
    app = FastAPI()
    app.state.service = "inventory"
    app.mcp()

    @app.middleware("http")
    async def add_service_header(request, call_next):
        response = await call_next(request)
        response.headers["X-Service"] = request.app.state.service
        return response

    with TestClient(app) as client:
        response = client.post("/mcp")
        assert response.headers["X-Service"] == "inventory"


def test_mcp_lifespans_and_routes():
    events = []

    @asynccontextmanager
    async def lifespan(app):
        events.append("start app")
        yield
        events.append("stop app")

    @asynccontextmanager
    async def mcp_lifespan(server):
        events.append(f"start {server.name}")
        yield {}
        events.append(f"stop {server.name}")

    app = FastAPI(lifespan=lifespan)

    @app.get("/before")
    async def before():
        return "before"

    app.mcp(name="first", lifespan=mcp_lifespan)
    app.mcp("/assistant", "second", lifespan=mcp_lifespan)

    @app.get("/after")
    async def after():
        return "after"

    assert set(app.openapi()["paths"]) == {"/before", "/after"}
    for _ in range(2):
        events.clear()
        with TestClient(app, root_path="/api") as client:
            assert client.get("/api/before").json() == "before"
            assert client.get("/api/after").json() == "after"
            assert client.get("/api/mcp").status_code == 405
            for path in ("/api/mcp", "/api/assistant"):
                response = client.post(
                    path, headers={"origin": "https://other.example"}
                )
                assert response.status_code == 403
        assert events == [
            "start app",
            "start first",
            "start second",
            "stop second",
            "stop first",
            "stop app",
        ]


def test_mcp_auth_and_discovery(monkeypatch):
    from fastmcp.server.auth import RemoteAuthProvider, StaticTokenVerifier
    from pydantic import AnyHttpUrl

    monkeypatch.setenv("FASTAPI_PUBLIC_URL", "https://app.example")
    app = FastAPI()
    auth = RemoteAuthProvider(
        token_verifier=StaticTokenVerifier(tokens={}),
        authorization_servers=[AnyHttpUrl("https://auth.example")],
        base_url="https://app.example",
    )
    app.mcp("/assistant", auth=auth)
    with TestClient(
        app, headers={"host": "app.example"}, follow_redirects=False
    ) as client:
        response = client.post("/assistant")
        assert response.status_code == 401
        path = "/.well-known/oauth-protected-resource/assistant"
        assert (
            f'resource_metadata="https://app.example{path}"'
            in response.headers["www-authenticate"]
        )
        assert client.get(path).json()["resource"] == "https://app.example/assistant"
        assert (
            client.post("/assistant", headers={"host": "other.example"}).status_code
            == 421
        )


def test_mcp_rejects_late_auth():
    from fastmcp.server.auth import StaticTokenVerifier

    app = FastAPI()
    mcp = app.mcp()
    mcp.auth = StaticTokenVerifier(tokens={})
    with pytest.raises(RuntimeError, match=r"app\.mcp\(auth="), TestClient(app):
        pytest.fail("startup succeeded")  # pragma: no cover


def test_mcp_rejects_duplicate_endpoint():
    app = FastAPI()
    app.mcp()
    with pytest.raises(ValueError, match="/mcp"):
        app.mcp()
