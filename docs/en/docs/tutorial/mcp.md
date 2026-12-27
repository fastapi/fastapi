# MCP - Model Context Protocol { #mcp-model-context-protocol }

You can add an **MCP server** to your **FastAPI** application.

## What is MCP? { #what-is-mcp }

The [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) lets AI applications discover and use **tools** provided by a server.

For example, if you have an online store, you can turn a Python function that checks your stock into a tool.

An AI assistant (like Codex/ChatGPT or Claude) could call that tool to answer a question like "Do we have a plumbus in stock?"

## Install FastAPI with MCP support { #install-fastapi-with-mcp-support }

Install **FastAPI** with the `mcp` extra to include [FastMCP](https://gofastmcp.com/).

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Create an MCP server { #create-an-mcp-server }

Create a file `main.py` with the following code.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` creates a **FastMCP** server at `/mcp`.

The decorator `@mcp.tool` makes `get_stock` available as a tool. FastMCP uses the function's docstring and type annotations to tell clients what the tool does and what arguments it takes.

## Try it out { #try-it-out }

Run your app as usual.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Connect an MCP client to `http://127.0.0.1:8000/mcp` using **Streamable HTTP**.

You can try it with the [FastMCP CLI](https://gofastmcp.com/docs/cli/client). Open another terminal in the same directory and list the available tools.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Now call `get_stock` with `item=plumbus`.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Use the same function in your API { #use-the-same-function-in-your-api }

For simple functions that don't use dependencies, you can use the same function as an MCP tool and a *path operation function*.

In this example, we add `@app.get()` to `get_stock` and change the path of the MCP server with `app.mcp("/assistant")`.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Now you can open [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) in your browser and see `5`.

To call the tool from your MCP client, use the new URL `http://127.0.0.1:8000/assistant`.

The *path operation* appears in the [interactive API docs](http://127.0.0.1:8000/docs). MCP clients discover the tool directly from the MCP server.

## Dependencies and authentication { #dependencies-and-authentication }

/// warning

By default, anyone who can reach the MCP server can call its tools.

FastAPI dependencies, including [global dependencies](dependencies/global-dependencies.md), **don't apply to MCP tools**. For example, requiring authentication for `GET /items/{item}/stock` with a FastAPI dependency still leaves the `get_stock` tool open to MCP clients.

If you declare a parameter with only FastAPI's `Depends()`, FastMCP could expose it as an argument that the MCP client can provide. For example, this could happen with a dependency that [gets the current user](security/get-current-user.md).

///

To protect your MCP server, pass a [FastMCP authentication provider](https://gofastmcp.com/docs/servers/auth/authentication) when you create it with `app.mcp(auth=...)`.

### Use the same dependency function { #use-the-same-dependency-function }

[FastMCP has its own `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection). You can import it as `MCPDepends` and use it together with FastAPI's `Depends()` in the same `Annotated` type.

For example, you can get the inventory for your store from a dependency called `get_inventory()`.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

When you call the *path operation*, FastAPI uses `Depends(get_inventory)`. When you call the tool, FastMCP uses `MCPDepends(get_inventory)`.

In both cases, the client only provides `item`. The return value of `get_inventory()` goes into the `stock` parameter.

If your dependency has [sub-dependencies](dependencies/sub-dependencies.md), make sure both FastAPI and FastMCP can resolve them too.

## Learn more { #learn-more }

You can use the server returned by `app.mcp()` to add other MCP features, like **resources** and **prompts**. Learn more in the [FastMCP documentation](https://gofastmcp.com/docs/servers/server).

## Deploy your app { #deploy-your-app }

You can [deploy your **FastAPI** app](../deployment/index.md), including its MCP server, just like any other FastAPI app.

If you deploy your app on a public domain, set `FASTAPI_PUBLIC_URL` to your app's public URL, for example, `https://api.example.com`. This lets FastMCP accept requests for that host.

If you deploy to [FastAPI Cloud](../deployment/fastapicloud.md), `FASTAPI_PUBLIC_URL` is set automatically for you.
