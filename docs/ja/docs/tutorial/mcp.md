# MCP - Model Context Protocol { #mcp-model-context-protocol }

**FastAPI** アプリケーションに **MCP サーバー**を追加できます。

## MCP とは { #what-is-mcp }

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) を使うと、AI アプリケーションがサーバーの提供する**ツール**を検出して使用できます。

例えば、オンラインストアを運営している場合、在庫を確認する Python 関数をツールにできます。

AI アシスタント（Codex/ChatGPT や Claude など）は、そのツールを呼び出して「plumbus の在庫はありますか？」といった質問に答えられます。

## MCP サポート付きで FastAPI をインストール { #install-fastapi-with-mcp-support }

`mcp` extra を指定して **FastAPI** をインストールすると、[FastMCP](https://gofastmcp.com/) が含まれます。

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## MCP サーバーの作成 { #create-an-mcp-server }

次のコードで `main.py` ファイルを作成します。

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` は、`/mcp` に **FastMCP** サーバーを作成します。

デコレーター `@mcp.tool` によって、`get_stock` がツールとして利用可能になります。FastMCP は関数の docstring と型アノテーションを使って、ツールの機能と受け取る引数をクライアントに伝えます。

## 試してみる { #try-it-out }

通常どおりアプリを実行します。

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

**Streamable HTTP** を使って、MCP クライアントを `http://127.0.0.1:8000/mcp` に接続します。

[FastMCP CLI](https://gofastmcp.com/docs/cli/client) で試すことができます。同じディレクトリで別のターミナルを開き、利用可能なツールを一覧表示します。

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

次に、`item=plumbus` を指定して `get_stock` を呼び出します。

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## API で同じ関数を使用 { #use-the-same-function-in-your-api }

依存関係を使用しない単純な関数であれば、同じ関数を MCP ツールと *path operation 関数*として使用できます。

この例では、`get_stock` に `@app.get()` を追加し、`app.mcp("/assistant")` で MCP サーバーのパスを変更します。

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

これで、ブラウザーで [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) を開くと、`5` が表示されます。

MCP クライアントからツールを呼び出すには、新しい URL `http://127.0.0.1:8000/assistant` を使用します。

*path operation* は[対話的 API ドキュメント](http://127.0.0.1:8000/docs) に表示されます。MCP クライアントは MCP サーバーから直接ツールを検出します。

## 依存関係と認証 { #dependencies-and-authentication }

/// warning | 注意

デフォルトでは、MCP サーバーにアクセスできる人なら誰でも、そのツールを呼び出せます。

[グローバルな依存関係](dependencies/global-dependencies.md)を含め、FastAPI の依存関係は **MCP ツールには適用されません**。例えば、FastAPI の依存関係を使って `GET /items/{item}/stock` に認証を必須としても、MCP クライアントは引き続き `get_stock` ツールを認証なしで呼び出せます。

FastAPI の `Depends()` だけでパラメーターを宣言すると、FastMCP がそのパラメーターを MCP クライアントから指定できる引数として公開する可能性があります。例えば、[現在のユーザーを取得する](security/get-current-user.md)依存関係で、このようなことが起こり得ます。

///

MCP サーバーを保護するには、`app.mcp(auth=...)` で作成する際に [FastMCP 認証プロバイダー](https://gofastmcp.com/docs/servers/auth/authentication)を渡します。

### 同じ依存関数を使用 { #use-the-same-dependency-function }

[FastMCP には独自の `Depends()` があります](https://gofastmcp.com/docs/servers/dependency-injection)。これを `MCPDepends` としてインポートし、同じ `Annotated` 型の中で FastAPI の `Depends()` と併用できます。

例えば、`get_inventory()` という依存関係からストアの在庫情報を取得できます。

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

*path operation* を呼び出すと、FastAPI は `Depends(get_inventory)` を使用します。ツールを呼び出すと、FastMCP は `MCPDepends(get_inventory)` を使用します。

どちらの場合も、クライアントが指定するのは `item` だけです。`get_inventory()` の戻り値が `stock` パラメーターに渡されます。

依存関係に[サブ依存関係](dependencies/sub-dependencies.md)がある場合は、FastAPI と FastMCP の両方がそれらも解決できることを確認してください。

## 詳細 { #learn-more }

`app.mcp()` が返すサーバーを使って、**リソース**や**プロンプト**など、ほかの MCP 機能を追加できます。詳しくは [FastMCP ドキュメント](https://gofastmcp.com/docs/servers/server)を参照してください。

## アプリのデプロイ { #deploy-your-app }

MCP サーバーを含む **FastAPI** アプリも、ほかの FastAPI アプリと同じように[デプロイできます](../deployment/index.md)。

公開ドメインにアプリをデプロイする場合は、`FASTAPI_PUBLIC_URL` にアプリの公開 URL（例えば `https://api.example.com`）を設定します。これにより、FastMCP がそのホストへのリクエストを受け付けられるようになります。

[FastAPI Cloud](../deployment/fastapicloud.md) にデプロイする場合、`FASTAPI_PUBLIC_URL` は自動的に設定されます。
