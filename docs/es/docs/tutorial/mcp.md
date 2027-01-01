# MCP - Model Context Protocol { #mcp-model-context-protocol }

Puedes añadir un **servidor MCP** a tu aplicación **FastAPI**.

## ¿Qué es MCP? { #what-is-mcp }

El [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) permite que las aplicaciones de IA descubran y utilicen **herramientas** proporcionadas por un servidor.

Por ejemplo, si tienes una tienda online, puedes convertir una función de Python que revisa tus existencias en una herramienta.

Un asistente de IA (como Codex/ChatGPT o Claude) podría llamar a esa herramienta para responder a una pregunta como «¿Tenemos un plumbus en stock?».

## Instala FastAPI con soporte para MCP { #install-fastapi-with-mcp-support }

Instala **FastAPI** con el extra `mcp` para incluir [FastMCP](https://gofastmcp.com/).

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Crea un servidor MCP { #create-an-mcp-server }

Crea un archivo `main.py` con el siguiente código.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` crea un servidor **FastMCP** en `/mcp`.

El decorador `@mcp.tool` hace que `get_stock` esté disponible como herramienta. FastMCP utiliza el docstring y las anotaciones de tipos de la función para indicar a los clientes qué hace la herramienta y qué argumentos acepta.

## Pruébalo { #try-it-out }

Ejecuta tu aplicación como de costumbre.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Conecta un cliente MCP a `http://127.0.0.1:8000/mcp` usando **Streamable HTTP**.

Puedes probarlo con la [CLI de FastMCP](https://gofastmcp.com/docs/cli/client). Abre otra terminal en el mismo directorio y lista las herramientas disponibles.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Ahora llama a `get_stock` con `item=plumbus`.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Usa la misma función en tu API { #use-the-same-function-in-your-api }

Para funciones sencillas que no utilizan dependencias, puedes usar la misma función como herramienta MCP y como *path operation function*.

En este ejemplo, añadimos `@app.get()` a `get_stock` y cambiamos el path del servidor MCP con `app.mcp("/assistant")`.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Ahora puedes abrir [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) en tu navegador y ver `5`.

Para llamar a la herramienta desde tu cliente MCP, usa la nueva URL `http://127.0.0.1:8000/assistant`.

La *path operation* aparece en la [documentación interactiva de la API](http://127.0.0.1:8000/docs). Los clientes MCP descubren la herramienta directamente desde el servidor MCP.

## Dependencias y autenticación { #dependencies-and-authentication }

/// warning | Advertencia

Por defecto, cualquiera que pueda acceder al servidor MCP puede llamar a sus herramientas.

Las dependencias de FastAPI, incluidas las [dependencias globales](dependencies/global-dependencies.md), **no se aplican a las herramientas MCP**. Por ejemplo, exigir autenticación para `GET /items/{item}/stock` mediante una dependencia de FastAPI sigue dejando la herramienta `get_stock` accesible para los clientes MCP.

Si declaras un parámetro solo con `Depends()` de FastAPI, FastMCP podría exponerlo como un argumento que el cliente MCP puede proporcionar. Por ejemplo, esto podría ocurrir con una dependencia que [obtiene el usuario actual](security/get-current-user.md).

///

Para proteger tu servidor MCP, pasa un [proveedor de autenticación de FastMCP](https://gofastmcp.com/docs/servers/auth/authentication) cuando lo crees con `app.mcp(auth=...)`.

### Usa la misma función de dependencia { #use-the-same-dependency-function }

[FastMCP tiene su propio `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection). Puedes importarlo como `MCPDepends` y usarlo junto con el `Depends()` de FastAPI en el mismo tipo `Annotated`.

Por ejemplo, puedes obtener el inventario de tu tienda desde una dependencia llamada `get_inventory()`.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

Cuando llamas a la *path operation*, FastAPI utiliza `Depends(get_inventory)`. Cuando llamas a la herramienta, FastMCP utiliza `MCPDepends(get_inventory)`.

En ambos casos, el cliente solo proporciona `item`. El valor de retorno de `get_inventory()` se pasa al parámetro `stock`.

Si tu dependencia tiene [subdependencias](dependencies/sub-dependencies.md), asegúrate de que tanto FastAPI como FastMCP también puedan resolverlas.

## Aprende más { #learn-more }

Puedes usar el servidor devuelto por `app.mcp()` para añadir otras funcionalidades de MCP, como **recursos** y **prompts**. Aprende más en la [documentación de FastMCP](https://gofastmcp.com/docs/servers/server).

## Despliega tu aplicación { #deploy-your-app }

Puedes [desplegar tu aplicación **FastAPI**](../deployment/index.md), incluido su servidor MCP, como cualquier otra aplicación FastAPI.

Si despliegas tu aplicación en un dominio público, establece `FASTAPI_PUBLIC_URL` en la URL pública de tu aplicación, por ejemplo, `https://api.example.com`. Esto permite que FastMCP acepte requests para ese host.

Si despliegas en [FastAPI Cloud](../deployment/fastapicloud.md), `FASTAPI_PUBLIC_URL` se configura automáticamente por ti.
