import pytest
from fastapi.testclient import TestClient

pytest.importorskip("httpx2")
pytest.importorskip("pydantic", minversion="2.12")
pytest.importorskip("fastmcp")

from docs_src.mcp_ import tutorial001, tutorial002, tutorial003  # noqa: E402


@pytest.mark.anyio
@pytest.mark.parametrize("anyio_backend", ["asyncio"])
@pytest.mark.parametrize(
    ("app", "path"),
    [
        (tutorial001.app, "/mcp"),
        (tutorial002.app, "/assistant"),
        (tutorial003.app, "/assistant"),
    ],
)
async def test_get_stock(app, path, anyio_backend):
    from fastmcp.utilities.asgi_transport import run_asgi_lifespan
    from fastmcp.utilities.tests import ASGIServer

    server = ASGIServer(url=f"http://127.0.0.1{path}", app=app, transport_type="http")
    async with run_asgi_lifespan(app), server.client() as client:
        (tool,) = await client.list_tools()
        assert tool.name == "get_stock"
        assert set(tool.input_schema["properties"]) == {"item"}
        result = await client.call_tool("get_stock", {"item": "plumbus"})
        assert result.data == 5
        result = await client.call_tool(
            "get_stock",
            {"item": "plumbus", "stock": {"plumbus": 42}},
            raise_on_error=False,
        )
        assert result.is_error


@pytest.mark.parametrize("app", [tutorial002.app, tutorial003.app])
def test_stock_path_operation(app):
    with TestClient(app) as client:
        assert client.get("/items/plumbus/stock").json() == 5
        paths = client.get("/openapi.json").json()["paths"]
        assert set(paths) == {"/items/{item}/stock"}
        operation = paths["/items/{item}/stock"]["get"]
        assert [param["name"] for param in operation["parameters"]] == ["item"]
        assert "requestBody" not in operation
