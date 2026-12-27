import os
from collections.abc import AsyncGenerator, Callable
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Any, Generic, ParamSpec
from urllib.parse import urlsplit

from fastapi.routing import _merge_lifespan_context, iter_route_contexts
from starlette.routing import Route
from starlette.types import Receive, Scope, Send

if TYPE_CHECKING:
    from fastapi.applications import FastAPI
    from fastmcp import FastMCP

    P = ParamSpec("P")

    # Infer FastMCP's constructor signature and prepend the optional HTTP path.
    class _MCP(Generic[P]):
        def __init__(self, factory: Callable[P, FastMCP]) -> None: ...

        def __call__(
            self, path: str = "/mcp", *args: P.args, **kwargs: P.kwargs
        ) -> FastMCP: ...


class _MCPRoute(Route):
    async def handle(self, scope: Scope, receive: Receive, send: Send) -> None:
        # FastMCP sets scope["app"]. Keep request.app intact for FastAPI middleware.
        await super().handle(dict(scope), receive, send)


def create_mcp(app: "FastAPI", path: str, *args: Any, **kwargs: Any) -> "FastMCP":
    try:
        from fastmcp import FastMCP, settings
    except ImportError as exc:
        raise RuntimeError('To use app.mcp(), install "fastapi[mcp]".') from exc

    if not args:
        kwargs.setdefault("name", app.title)
    kwargs.setdefault("version", app.version)
    kwargs.setdefault("mask_error_details", True)
    server = FastMCP(*args, **kwargs)

    allowed_hosts = settings.http_allowed_hosts
    if host := urlsplit(os.getenv("FASTAPI_PUBLIC_URL", "")).hostname:
        allowed_hosts = [*(allowed_hosts or []), host]
    auth = server.auth
    http_app = server.http_app(
        path=path,
        stateless_http=True,
        host_origin_protection=True,
        allowed_hosts=allowed_hosts,
    )

    # OAuth discovery can live outside the MCP path. Route only the declared
    # paths through the full app, including its authentication middleware.
    routes = []
    for route in http_app.routes:
        assert isinstance(route, Route)
        if any(
            existing.path == route.path
            and isinstance(existing.route, Route)
            and (
                not existing.methods
                or not route.methods
                or existing.methods & route.methods
            )
            for existing in iter_route_contexts(app.routes)
        ):
            raise ValueError(f"MCP route {route.path!r} is already registered")
        routes.append(
            _MCPRoute(
                route.path,
                http_app,
                methods=route.methods,
                name=route.name,
                include_in_schema=False,
            )
        )
    app.router.routes.extend(routes)
    app.router._mark_routes_changed()

    @asynccontextmanager
    async def mcp_lifespan(app: "FastAPI") -> AsyncGenerator[None]:
        # FastMCP captures auth when building the HTTP app.
        if server.auth is not auth:
            raise RuntimeError(
                "Set auth with app.mcp(auth=...) instead of changing it later."
            )
        async with http_app.lifespan(http_app):
            yield

    app.router.lifespan_context = _merge_lifespan_context(
        app.router.lifespan_context, mcp_lifespan
    )
    return server
