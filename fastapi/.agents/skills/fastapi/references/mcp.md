# MCP servers

`app.mcp()` creates a FastMCP server at `/mcp` using stateless Streamable HTTP. Use `app.mcp("/assistant")` for a custom path. FastAPI handles the server's lifespan.

To protect the server, pass a FastMCP authentication provider with `app.mcp(auth=...)`. Even global FastAPI authentication dependencies don't apply to MCP tools.

Use `fastmcp.dependencies.Depends` for tool dependencies. FastMCP can expose a parameter declared with only FastAPI's `Depends()` as a tool argument. To [share a dependency function](https://fastapi.tiangolo.com/tutorial/mcp/#use-the-same-dependency-function), include both `Depends()` markers in `Annotated`.

For public deployments, set `FASTAPI_PUBLIC_URL` to the app's public URL. FastAPI Cloud sets it automatically.
