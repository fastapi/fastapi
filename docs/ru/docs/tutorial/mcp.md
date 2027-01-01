# MCP - Model Context Protocol { #mcp-model-context-protocol }

Вы можете добавить **MCP-сервер** в своё приложение **FastAPI**.

## Что такое MCP? { #what-is-mcp }

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) позволяет приложениям на основе ИИ обнаруживать и использовать **инструменты**, предоставляемые сервером.

Например, если у вас есть интернет-магазин, вы можете превратить Python-функцию, которая проверяет наличие товаров, в инструмент.

ИИ-ассистент (например, Codex/ChatGPT или Claude) сможет вызвать этот инструмент, чтобы ответить на вопрос вроде «Есть ли у нас плюмбус в наличии?»

## Установка FastAPI с поддержкой MCP { #install-fastapi-with-mcp-support }

Установите **FastAPI** с дополнительным набором зависимостей `mcp`, чтобы включить [FastMCP](https://gofastmcp.com/).

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Создание MCP-сервера { #create-an-mcp-server }

Создайте файл `main.py` со следующим кодом.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` создаёт сервер **FastMCP** по пути `/mcp`.

Декоратор `@mcp.tool` делает `get_stock` доступной в качестве инструмента. FastMCP использует строку документации и аннотации типов функции, чтобы сообщить клиентам, что делает инструмент и какие аргументы он принимает.

## Попробуйте { #try-it-out }

Запустите приложение как обычно.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Подключите MCP-клиент к `http://127.0.0.1:8000/mcp` с помощью **Streamable HTTP**.

Вы можете попробовать это с помощью [FastMCP CLI](https://gofastmcp.com/docs/cli/client). Откройте ещё один терминал в том же каталоге и выведите список доступных инструментов.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Теперь вызовите `get_stock` с `item=plumbus`.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Использование той же функции в вашем API { #use-the-same-function-in-your-api }

Простые функции, которые не используют зависимости, можно использовать одновременно как MCP-инструменты и как *функции-обработчики пути*.

В этом примере мы добавляем `@app.get()` к `get_stock` и меняем путь MCP-сервера с помощью `app.mcp("/assistant")`.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Теперь вы можете открыть [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) в браузере и увидеть `5`.

Чтобы вызвать инструмент из MCP-клиента, используйте новый URL `http://127.0.0.1:8000/assistant`.

*Операция пути* отображается в [интерактивной документации API](http://127.0.0.1:8000/docs). MCP-клиенты обнаруживают инструмент непосредственно через MCP-сервер.

## Зависимости и аутентификация { #dependencies-and-authentication }

/// warning | Предупреждение

По умолчанию любой, кто может подключиться к MCP-серверу, может вызывать его инструменты.

Зависимости FastAPI, включая [глобальные зависимости](dependencies/global-dependencies.md), **не применяются к MCP-инструментам**. Например, даже если вы требуете аутентификацию для `GET /items/{item}/stock` с помощью зависимости FastAPI, инструмент `get_stock` остаётся открытым для MCP-клиентов.

Если вы объявите параметр только с помощью `Depends()` из FastAPI, FastMCP может сделать его доступным как аргумент, который может передать MCP-клиент. Например, это может произойти с зависимостью, которая [получает текущего пользователя](security/get-current-user.md).

///

Чтобы защитить MCP-сервер, передайте [провайдер аутентификации FastMCP](https://gofastmcp.com/docs/servers/auth/authentication) при его создании с помощью `app.mcp(auth=...)`.

### Использование одной и той же функции зависимости { #use-the-same-dependency-function }

[У FastMCP есть собственный `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection). Вы можете импортировать его как `MCPDepends` и использовать вместе с `Depends()` из FastAPI в одном типе `Annotated`.

Например, вы можете получать данные о запасах вашего магазина из зависимости с именем `get_inventory()`.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

Когда вы вызываете *операцию пути*, FastAPI использует `Depends(get_inventory)`. Когда вы вызываете инструмент, FastMCP использует `MCPDepends(get_inventory)`.

В обоих случаях клиент передаёт только `item`. Возвращаемое значение `get_inventory()` передаётся в параметр `stock`.

Если у вашей зависимости есть [подзависимости](dependencies/sub-dependencies.md), убедитесь, что и FastAPI, и FastMCP могут разрешить их тоже.

## Узнайте больше { #learn-more }

Вы можете использовать сервер, возвращаемый `app.mcp()`, чтобы добавить другие возможности MCP, такие как **ресурсы** и **промпты**. Подробнее читайте в [документации FastMCP](https://gofastmcp.com/docs/servers/server).

## Развёртывание приложения { #deploy-your-app }

Вы можете [развернуть своё приложение **FastAPI**](../deployment/index.md), включая его MCP-сервер, так же, как любое другое приложение FastAPI.

Если вы развёртываете приложение на публичном домене, задайте для `FASTAPI_PUBLIC_URL` публичный URL вашего приложения, например `https://api.example.com`. Это позволит FastMCP принимать HTTP-запросы для этого хоста.

При развёртывании в [FastAPI Cloud](../deployment/fastapicloud.md) значение `FASTAPI_PUBLIC_URL` задаётся автоматически.
