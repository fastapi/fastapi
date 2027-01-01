# MCP – Model Context Protocol { #mcp-model-context-protocol }

Sie können Ihrer **FastAPI**-Anwendung einen **MCP-Server** hinzufügen.

## Was ist MCP? { #what-is-mcp }

Das [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) ermöglicht es KI-Anwendungen, von einem Server bereitgestellte **Tools** zu entdecken und zu verwenden.

Wenn Sie beispielsweise einen Onlineshop haben, können Sie eine Python-Funktion, die Ihren Lagerbestand prüft, in ein Tool verwandeln.

Ein KI-Assistent (wie Codex/ChatGPT oder Claude) könnte dieses Tool aufrufen, um eine Frage wie „Haben wir einen Plumbus auf Lager?“ zu beantworten.

## FastAPI mit MCP-Unterstützung installieren { #install-fastapi-with-mcp-support }

Installieren Sie **FastAPI** mit dem Extra `mcp`, um [FastMCP](https://gofastmcp.com/) einzuschließen.

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Einen MCP-Server erstellen { #create-an-mcp-server }

Erstellen Sie eine Datei `main.py` mit folgendem Code.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` erstellt einen **FastMCP**-Server unter `/mcp`.

Der Dekorator `@mcp.tool` stellt `get_stock` als Tool bereit. FastMCP verwendet den Docstring und die Typannotationen der Funktion, um Clients mitzuteilen, was das Tool tut und welche Argumente es entgegennimmt.

## Ausprobieren { #try-it-out }

Führen Sie Ihre Anwendung wie gewohnt aus.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Verbinden Sie einen MCP-Client über **Streamable HTTP** mit `http://127.0.0.1:8000/mcp`.

Sie können dies mit dem [FastMCP-CLI](https://gofastmcp.com/docs/cli/client) ausprobieren. Öffnen Sie ein weiteres Terminal im selben Verzeichnis und listen Sie die verfügbaren Tools auf.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Rufen Sie nun `get_stock` mit `item=plumbus` auf.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Dieselbe Funktion in Ihrer API verwenden { #use-the-same-function-in-your-api }

Bei einfachen Funktionen, die keine Abhängigkeiten verwenden, können Sie dieselbe Funktion als MCP-Tool und als *Pfadoperation-Funktion* verwenden.

In diesem Beispiel fügen wir `@app.get()` zu `get_stock` hinzu und ändern den Pfad des MCP-Servers mit `app.mcp("/assistant")`.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Jetzt können Sie [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) in Ihrem Browser öffnen und sehen `5`.

Um das Tool von Ihrem MCP-Client aus aufzurufen, verwenden Sie die neue URL `http://127.0.0.1:8000/assistant`.

Die *Pfadoperation* erscheint in der [interaktiven API-Dokumentation](http://127.0.0.1:8000/docs). MCP-Clients entdecken das Tool direkt über den MCP-Server.

## Abhängigkeiten und Authentifizierung { #dependencies-and-authentication }

/// warning | Achtung

Standardmäßig kann jeder, der den MCP-Server erreichen kann, dessen Tools aufrufen.

FastAPI-Abhängigkeiten, einschließlich [globaler Abhängigkeiten](dependencies/global-dependencies.md), **gelten nicht für MCP-Tools**. Wenn Sie beispielsweise mit einer FastAPI-Abhängigkeit eine Authentifizierung für `GET /items/{item}/stock` verlangen, bleibt das Tool `get_stock` für MCP-Clients weiterhin frei zugänglich.

Wenn Sie einen Parameter nur mit FastAPIs `Depends()` deklarieren, könnte FastMCP ihn als Argument bereitstellen, das der MCP-Client übergeben kann. Dies könnte beispielsweise bei einer Abhängigkeit passieren, die [den aktuellen Benutzer abruft](security/get-current-user.md).

///

Um Ihren MCP-Server zu schützen, übergeben Sie einen [FastMCP-Authentifizierungsanbieter](https://gofastmcp.com/docs/servers/auth/authentication), wenn Sie ihn mit `app.mcp(auth=...)` erstellen.

### Dieselbe Abhängigkeitsfunktion verwenden { #use-the-same-dependency-function }

[FastMCP hat sein eigenes `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection). Sie können es als `MCPDepends` importieren und zusammen mit FastAPIs `Depends()` im selben `Annotated`-Typ verwenden.

Sie können beispielsweise den Lagerbestand Ihres Shops über eine Abhängigkeit namens `get_inventory()` abrufen.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

Wenn Sie die *Pfadoperation* aufrufen, verwendet FastAPI `Depends(get_inventory)`. Wenn Sie das Tool aufrufen, verwendet FastMCP `MCPDepends(get_inventory)`.

In beiden Fällen übergibt der Client nur `item`. Der Rückgabewert von `get_inventory()` wird an den Parameter `stock` übergeben.

Wenn Ihre Abhängigkeit [Unterabhängigkeiten](dependencies/sub-dependencies.md) hat, stellen Sie sicher, dass sowohl FastAPI als auch FastMCP diese ebenfalls auflösen können.

## Mehr erfahren { #learn-more }

Sie können den von `app.mcp()` zurückgegebenen Server verwenden, um weitere MCP-Funktionen wie **Ressourcen** und **Prompts** hinzuzufügen. Erfahren Sie mehr in der [FastMCP-Dokumentation](https://gofastmcp.com/docs/servers/server).

## Ihre Anwendung deployen { #deploy-your-app }

Sie können [Ihre **FastAPI**-Anwendung deployen](../deployment/index.md), einschließlich ihres MCP-Servers, genau wie jede andere FastAPI-Anwendung.

Wenn Sie Ihre Anwendung unter einer öffentlichen Domain deployen, setzen Sie `FASTAPI_PUBLIC_URL` auf die öffentliche URL Ihrer Anwendung, zum Beispiel `https://api.example.com`. Dadurch kann FastMCP Requests für diesen Host akzeptieren.

Wenn Sie auf [FastAPI Cloud](../deployment/fastapicloud.md) deployen, wird `FASTAPI_PUBLIC_URL` automatisch für Sie gesetzt.
