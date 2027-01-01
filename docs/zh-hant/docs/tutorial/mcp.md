# MCP - 模型上下文協定 { #mcp-model-context-protocol }

你可以在 **FastAPI** 應用程式中加入 **MCP 伺服器**。

## 什麼是 MCP？ { #what-is-mcp }

[模型上下文協定（Model Context Protocol，MCP）](https://modelcontextprotocol.io/docs/getting-started/intro) 讓 AI 應用程式能夠探索並使用伺服器提供的**工具**。

例如，如果你經營一家網路商店，就可以將檢查庫存的 Python 函式轉換成工具。

AI 助理（例如 Codex/ChatGPT 或 Claude）就能呼叫這個工具，回答「我們還有 plumbus 的庫存嗎？」之類的問題。

## 安裝支援 MCP 的 FastAPI { #install-fastapi-with-mcp-support }

安裝 **FastAPI** 時加入 `mcp` 額外選項，即可一併安裝 [FastMCP](https://gofastmcp.com/)。

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## 建立 MCP 伺服器 { #create-an-mcp-server }

建立一個 `main.py` 檔案，內容如下。

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` 會在 `/mcp` 建立 **FastMCP** 伺服器。

裝飾器 `@mcp.tool` 會將 `get_stock` 公開為可用的工具。FastMCP 會使用函式的文件字串和型別註記，告訴用戶端這個工具的用途及其接受的引數。

## 試試看 { #try-it-out }

像平常一樣執行你的應用程式。

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

使用 **Streamable HTTP** 將 MCP 用戶端連線至 `http://127.0.0.1:8000/mcp`。

你可以使用 [FastMCP CLI](https://gofastmcp.com/docs/cli/client) 試試看。在同一個目錄中開啟另一個終端機，列出可用的工具。

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

接著以 `item=plumbus` 呼叫 `get_stock`。

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## 在 API 中使用同一個函式 { #use-the-same-function-in-your-api }

對於不使用依賴的簡單函式，你可以將同一個函式同時用作 MCP 工具和*路徑操作函式*。

在這個範例中，我們為 `get_stock` 加上 `@app.get()`，並使用 `app.mcp("/assistant")` 變更 MCP 伺服器的路徑。

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

現在你可以在瀏覽器中開啟 [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock)，並看到 `5`。

若要從 MCP 用戶端呼叫這個工具，請使用新的 URL `http://127.0.0.1:8000/assistant`。

這個*路徑操作*會出現在[互動式 API 文件](http://127.0.0.1:8000/docs)中。MCP 用戶端則直接從 MCP 伺服器探索工具。

## 依賴與身分驗證 { #dependencies-and-authentication }

/// warning | 警告

預設情況下，任何能連線至 MCP 伺服器的人都可以呼叫其工具。

FastAPI 的依賴（包括[全域依賴](dependencies/global-dependencies.md)）**不適用於 MCP 工具**。例如，即使透過 FastAPI 依賴要求對 `GET /items/{item}/stock` 進行身分驗證，`get_stock` 工具仍然對 MCP 用戶端開放。

如果你宣告參數時只使用 FastAPI 的 `Depends()`，FastMCP 可能會將它公開為 MCP 用戶端可提供的引數。例如，用來[取得目前使用者](security/get-current-user.md)的依賴就可能發生這種情況。

///

若要保護你的 MCP 伺服器，請在使用 `app.mcp(auth=...)` 建立伺服器時，傳入 [FastMCP 身分驗證提供者](https://gofastmcp.com/docs/servers/auth/authentication)。

### 使用同一個依賴函式 { #use-the-same-dependency-function }

[FastMCP 有自己的 `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection)。你可以將它匯入為 `MCPDepends`，並在同一個 `Annotated` 型別中與 FastAPI 的 `Depends()` 一起使用。

例如，你可以透過名為 `get_inventory()` 的依賴取得商店的庫存。

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

當你呼叫*路徑操作*時，FastAPI 會使用 `Depends(get_inventory)`。當你呼叫工具時，FastMCP 會使用 `MCPDepends(get_inventory)`。

在這兩種情況下，用戶端都只需提供 `item`。`get_inventory()` 的回傳值會傳入 `stock` 參數。

如果你的依賴具有[子依賴](dependencies/sub-dependencies.md)，請確保 FastAPI 和 FastMCP 都能解析它們。

## 了解更多 { #learn-more }

你可以使用 `app.mcp()` 回傳的伺服器來加入其他 MCP 功能，例如**資源**和**提示詞**。詳情請參閱 [FastMCP 文件](https://gofastmcp.com/docs/servers/server)。

## 部署你的應用程式 { #deploy-your-app }

你可以像部署其他 FastAPI 應用程式一樣，[部署你的 **FastAPI** 應用程式](../deployment/index.md)，包含其 MCP 伺服器。

如果你將應用程式部署在公開網域上，請將 `FASTAPI_PUBLIC_URL` 設為應用程式的公開 URL，例如 `https://api.example.com`。這樣 FastMCP 就能接受傳送至該主機的請求。

如果你部署至 [FastAPI Cloud](../deployment/fastapicloud.md)，系統會自動為你設定 `FASTAPI_PUBLIC_URL`。
