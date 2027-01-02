# MCP - 模型上下文协议 { #mcp-model-context-protocol }

你可以向 **FastAPI** 应用添加 **MCP 服务器**。

## 什么是 MCP？ { #what-is-mcp }

[模型上下文协议（MCP）](https://modelcontextprotocol.io/docs/getting-started/intro)让 AI 应用能够发现并使用服务器提供的**工具**。

例如，如果你有一家网店，就可以将检查库存的 Python 函数转换为工具。

AI 助手（如 Codex/ChatGPT 或 Claude）可以调用该工具，回答“我们有 plumbus 的库存吗？”这样的问题。

## 安装支持 MCP 的 FastAPI { #install-fastapi-with-mcp-support }

安装 **FastAPI** 时添加 `mcp` 可选依赖，以包含 [FastMCP](https://gofastmcp.com/)。

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## 创建 MCP 服务器 { #create-an-mcp-server }

创建文件 `main.py`，并写入以下代码。

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` 会在 `/mcp` 路径下创建一个 **FastMCP** 服务器。

装饰器 `@mcp.tool` 将 `get_stock` 暴露为工具。FastMCP 使用函数的文档字符串和类型注解，向客户端说明该工具的用途及其接受的参数。

## 试用 { #try-it-out }

像往常一样运行应用。

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

使用 **Streamable HTTP** 将 MCP 客户端连接到 `http://127.0.0.1:8000/mcp`。

你可以使用 [FastMCP CLI](https://gofastmcp.com/docs/cli/client) 进行测试。在同一目录下打开另一个终端，列出可用的工具。

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

现在使用 `item=plumbus` 调用 `get_stock`。

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## 在 API 中使用同一个函数 { #use-the-same-function-in-your-api }

对于不使用依赖项的简单函数，你可以将同一个函数同时用作 MCP 工具和*路径操作函数*。

在这个示例中，我们为 `get_stock` 添加了 `@app.get()`，并通过 `app.mcp("/assistant")` 更改 MCP 服务器的路径。

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

现在，你可以在浏览器中打开 [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock)，看到返回值 `5`。

要从 MCP 客户端调用该工具，请使用新 URL `http://127.0.0.1:8000/assistant`。

该*路径操作*会显示在[交互式 API 文档](http://127.0.0.1:8000/docs)中。MCP 客户端则直接从 MCP 服务器发现该工具。

## 依赖项与身份验证 { #dependencies-and-authentication }

/// warning | 警告

默认情况下，任何能访问 MCP 服务器的人都可以调用其工具。

FastAPI 依赖项（包括[全局依赖项](dependencies/global-dependencies.md)）**不适用于 MCP 工具**。例如，即使通过 FastAPI 依赖项要求对 `GET /items/{item}/stock` 进行身份验证，`get_stock` 工具仍然对 MCP 客户端开放。

如果你仅使用 FastAPI 的 `Depends()` 声明参数，FastMCP 可能会将其暴露为 MCP 客户端可以提供的参数。例如，[获取当前用户](security/get-current-user.md)的依赖项就可能出现这种情况。

///

要保护 MCP 服务器，请在创建时通过 `app.mcp(auth=...)` 传入 [FastMCP 身份验证提供程序](https://gofastmcp.com/docs/servers/auth/authentication)。

### 使用同一个依赖函数 { #use-the-same-dependency-function }

[FastMCP 有自己的 `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection)。你可以将其导入为 `MCPDepends`，并在同一个 `Annotated` 类型中与 FastAPI 的 `Depends()` 一起使用。

例如，你可以通过名为 `get_inventory()` 的依赖项获取商店库存。

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

调用*路径操作*时，FastAPI 使用 `Depends(get_inventory)`。调用工具时，FastMCP 使用 `MCPDepends(get_inventory)`。

在这两种情况下，客户端都只需提供 `item`。`get_inventory()` 的返回值会传入 `stock` 参数。

如果你的依赖项有[子依赖项](dependencies/sub-dependencies.md)，请确保 FastAPI 和 FastMCP 都能解析它们。

## 了解更多 { #learn-more }

你可以使用 `app.mcp()` 返回的服务器添加其他 MCP 功能，例如**资源**和**提示词**。更多信息请参阅 [FastMCP 文档](https://gofastmcp.com/docs/servers/server)。

## 部署应用 { #deploy-your-app }

你可以像部署其他 FastAPI 应用一样，[部署你的 **FastAPI** 应用](../deployment/index.md)，包括其中的 MCP 服务器。

如果将应用部署在公共域名上，请将 `FASTAPI_PUBLIC_URL` 设置为应用的公共 URL，例如 `https://api.example.com`。这样 FastMCP 就可以接受发往该主机的请求。

如果部署到 [FastAPI Cloud](../deployment/fastapicloud.md)，系统会自动为你设置 `FASTAPI_PUBLIC_URL`。
