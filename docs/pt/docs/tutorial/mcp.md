# MCP - Model Context Protocol { #mcp-model-context-protocol }

Você pode adicionar um **servidor MCP** à sua aplicação **FastAPI**.

## O que é MCP? { #what-is-mcp }

O [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) permite que aplicações de IA descubram e usem **ferramentas** fornecidas por um servidor.

Por exemplo, se você tem uma loja online, pode transformar uma função Python que consulta seu estoque em uma ferramenta.

Um assistente de IA (como Codex/ChatGPT ou Claude) poderia chamar essa ferramenta para responder a uma pergunta como "Temos um plumbus em estoque?"

## Instale o FastAPI com suporte a MCP { #install-fastapi-with-mcp-support }

Instale o **FastAPI** com o extra `mcp` para incluir o [FastMCP](https://gofastmcp.com/).

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Crie um servidor MCP { #create-an-mcp-server }

Crie um arquivo `main.py` com o código a seguir.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` cria um servidor **FastMCP** em `/mcp`.

O decorador `@mcp.tool` disponibiliza `get_stock` como uma ferramenta. O FastMCP usa a docstring e as anotações de tipo da função para informar aos clientes o que a ferramenta faz e quais argumentos aceita.

## Experimente { #try-it-out }

Execute sua aplicação como de costume.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Conecte um cliente MCP a `http://127.0.0.1:8000/mcp` usando **Streamable HTTP**.

Você pode experimentar com a [CLI do FastMCP](https://gofastmcp.com/docs/cli/client). Abra outro terminal no mesmo diretório e liste as ferramentas disponíveis.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Agora chame `get_stock` com `item=plumbus`.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Use a mesma função na sua API { #use-the-same-function-in-your-api }

Para funções simples que não usam dependências, você pode usar a mesma função como uma ferramenta MCP e uma *função de operação de rota*.

Neste exemplo, adicionamos `@app.get()` a `get_stock` e alteramos o path do servidor MCP com `app.mcp("/assistant")`.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Agora você pode abrir [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) no navegador e ver `5`.

Para chamar a ferramenta a partir do seu cliente MCP, use a nova URL `http://127.0.0.1:8000/assistant`.

A *operação de rota* aparece na [documentação interativa da API](http://127.0.0.1:8000/docs). Os clientes MCP descobrem a ferramenta diretamente no servidor MCP.

## Dependências e autenticação { #dependencies-and-authentication }

/// warning | Atenção

Por padrão, qualquer pessoa que consiga acessar o servidor MCP pode chamar suas ferramentas.

As dependências do FastAPI, incluindo [dependências globais](dependencies/global-dependencies.md), **não se aplicam às ferramentas MCP**. Por exemplo, exigir autenticação para `GET /items/{item}/stock` com uma dependência do FastAPI ainda deixa a ferramenta `get_stock` aberta aos clientes MCP.

Se você declarar um parâmetro apenas com o `Depends()` do FastAPI, o FastMCP poderá expô-lo como um argumento que o cliente MCP pode fornecer. Por exemplo, isso pode acontecer com uma dependência que [obtém o usuário atual](security/get-current-user.md).

///

Para proteger seu servidor MCP, passe um [provedor de autenticação do FastMCP](https://gofastmcp.com/docs/servers/auth/authentication) ao criá-lo com `app.mcp(auth=...)`.

### Use a mesma função de dependência { #use-the-same-dependency-function }

[O FastMCP tem seu próprio `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection). Você pode importá-lo como `MCPDepends` e usá-lo junto com o `Depends()` do FastAPI no mesmo tipo `Annotated`.

Por exemplo, você pode obter o inventário da sua loja a partir de uma dependência chamada `get_inventory()`.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

Quando você chama a *operação de rota*, o FastAPI usa `Depends(get_inventory)`. Quando chama a ferramenta, o FastMCP usa `MCPDepends(get_inventory)`.

Em ambos os casos, o cliente fornece apenas `item`. O valor de retorno de `get_inventory()` é passado para o parâmetro `stock`.

Se sua dependência tiver [subdependências](dependencies/sub-dependencies.md), certifique-se de que tanto o FastAPI quanto o FastMCP também consigam resolvê-las.

## Saiba mais { #learn-more }

Você pode usar o servidor retornado por `app.mcp()` para adicionar outras funcionalidades MCP, como **recursos** e **prompts**. Saiba mais na [documentação do FastMCP](https://gofastmcp.com/docs/servers/server).

## Implante sua aplicação { #deploy-your-app }

Você pode [implantar sua aplicação **FastAPI**](../deployment/index.md), incluindo seu servidor MCP, como qualquer outra aplicação FastAPI.

Se você implantar sua aplicação em um domínio público, defina `FASTAPI_PUBLIC_URL` com a URL pública da aplicação, por exemplo, `https://api.example.com`. Isso permite que o FastMCP aceite requests para esse host.

Se você implantar no [FastAPI Cloud](../deployment/fastapicloud.md), `FASTAPI_PUBLIC_URL` será definida automaticamente para você.
