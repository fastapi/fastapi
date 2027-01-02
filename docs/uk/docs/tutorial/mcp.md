# MCP - протокол контексту моделі { #mcp-model-context-protocol }

Ви можете додати **сервер MCP** до свого застосунку **FastAPI**.

## Що таке MCP? { #what-is-mcp }

[Протокол контексту моделі (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) дає змогу застосункам ШІ знаходити й використовувати **інструменти**, які надає сервер.

Наприклад, якщо у вас є інтернет-магазин, ви можете перетворити функцію Python, яка перевіряє запаси товарів, на інструмент.

Асистент ШІ (як-от Codex/ChatGPT або Claude) може викликати цей інструмент, щоб відповісти на запитання на кшталт «Чи є у нас плюмбус у наявності?»

## Установіть FastAPI з підтримкою MCP { #install-fastapi-with-mcp-support }

Установіть **FastAPI** з додатковим набором залежностей `mcp`, щоб включити [FastMCP](https://gofastmcp.com/).

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Створіть сервер MCP { #create-an-mcp-server }

Створіть файл `main.py` з таким кодом.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` створює сервер **FastMCP** за шляхом `/mcp`.

Декоратор `@mcp.tool` робить `get_stock` доступною як інструмент. FastMCP використовує строку документації функції та анотації типів, щоб повідомити клієнтам, що робить інструмент і які аргументи він приймає.

## Спробуйте { #try-it-out }

Запустіть застосунок як зазвичай.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Підключіть клієнт MCP до `http://127.0.0.1:8000/mcp` за допомогою **Streamable HTTP**.

Ви можете спробувати це за допомогою [FastMCP CLI](https://gofastmcp.com/docs/cli/client). Відкрийте інший термінал у тому самому каталозі та перегляньте список доступних інструментів.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Тепер викличте `get_stock` з `item=plumbus`.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Використовуйте ту саму функцію у своєму API { #use-the-same-function-in-your-api }

Прості функції, які не використовують залежностей, можна використовувати одночасно як інструмент MCP і як *функцію операції шляху*.

У цьому прикладі ми додаємо `@app.get()` до `get_stock` і змінюємо шлях сервера MCP за допомогою `app.mcp("/assistant")`.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Тепер ви можете відкрити [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) у браузері й побачити `5`.

Щоб викликати інструмент зі свого клієнта MCP, використовуйте нову URL-адресу `http://127.0.0.1:8000/assistant`.

*Операція шляху* відображається в [інтерактивній документації API](http://127.0.0.1:8000/docs). Клієнти MCP знаходять інструмент безпосередньо через сервер MCP.

## Залежності й автентифікація { #dependencies-and-authentication }

/// warning | Попередження

За замовчуванням будь-хто, хто має доступ до сервера MCP, може викликати його інструменти.

Залежності FastAPI, зокрема [глобальні залежності](dependencies/global-dependencies.md), **не застосовуються до інструментів MCP**. Наприклад, вимога автентифікації для `GET /items/{item}/stock` через залежність FastAPI все одно залишає інструмент `get_stock` відкритим для клієнтів MCP.

Якщо ви оголосите параметр лише з `Depends()` від FastAPI, FastMCP може надати його як аргумент, який може передавати клієнт MCP. Наприклад, це може статися із залежністю, яка [отримує поточного користувача](security/get-current-user.md).

///

Щоб захистити сервер MCP, передайте [провайдер автентифікації FastMCP](https://gofastmcp.com/docs/servers/auth/authentication) під час його створення за допомогою `app.mcp(auth=...)`.

### Використовуйте ту саму функцію залежності { #use-the-same-dependency-function }

[FastMCP має власний `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection). Ви можете імпортувати його як `MCPDepends` і використовувати разом із `Depends()` від FastAPI в одному типі `Annotated`.

Наприклад, ви можете отримати дані про запаси товарів у своєму магазині із залежності під назвою `get_inventory()`.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

Коли ви викликаєте *операцію шляху*, FastAPI використовує `Depends(get_inventory)`. Коли ви викликаєте інструмент, FastMCP використовує `MCPDepends(get_inventory)`.

В обох випадках клієнт передає лише `item`. Значення, яке повертає `get_inventory()`, потрапляє в параметр `stock`.

Якщо ваша залежність має [підзалежності](dependencies/sub-dependencies.md), переконайтеся, що і FastAPI, і FastMCP також можуть їх розв'язати.

## Дізнайтеся більше { #learn-more }

Ви можете використовувати сервер, який повертає `app.mcp()`, щоб додавати інші можливості MCP, як-от **ресурси** та **підсказки**. Дізнайтеся більше в [документації FastMCP](https://gofastmcp.com/docs/servers/server).

## Розгорніть застосунок { #deploy-your-app }

Ви можете [розгорнути свій застосунок **FastAPI**](../deployment/index.md), включно з його сервером MCP, так само, як будь-який інший застосунок FastAPI.

Якщо ви розгортаєте застосунок на публічному домені, задайте для `FASTAPI_PUBLIC_URL` публічну URL-адресу застосунку, наприклад `https://api.example.com`. Це дає змогу FastMCP приймати запити до цього хоста.

Якщо ви розгортаєте застосунок у [FastAPI Cloud](../deployment/fastapicloud.md), `FASTAPI_PUBLIC_URL` установлюється автоматично.
