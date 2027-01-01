# MCP - Model Context Protocol { #mcp-model-context-protocol }

**FastAPI** 애플리케이션에 **MCP 서버**를 추가할 수 있습니다.

## MCP란? { #what-is-mcp }

[Model Context Protocol(MCP)](https://modelcontextprotocol.io/docs/getting-started/intro)을 사용하면 AI 애플리케이션이 서버에서 제공하는 **도구**를 검색하고 사용할 수 있습니다.

예를 들어, 온라인 상점을 운영한다면 재고를 확인하는 Python 함수를 도구로 만들 수 있습니다.

AI 어시스턴트(Codex/ChatGPT 또는 Claude 등)는 이 도구를 호출하여 "plumbus 재고가 있나요?"와 같은 질문에 답할 수 있습니다.

## MCP 지원을 포함하여 FastAPI 설치하기 { #install-fastapi-with-mcp-support }

[FastMCP](https://gofastmcp.com/)를 포함하려면 `mcp` 추가 옵션으로 **FastAPI**를 설치하세요.

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## MCP 서버 만들기 { #create-an-mcp-server }

다음 코드로 `main.py` 파일을 만드세요.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()`는 `/mcp`에 **FastMCP** 서버를 생성합니다.

`@mcp.tool` 데코레이터는 `get_stock`을 도구로 사용할 수 있게 합니다. FastMCP는 함수의 독스트링과 타입 어노테이션을 사용하여 도구의 기능과 받는 인자를 클라이언트에 알려줍니다.

## 사용해 보기 { #try-it-out }

평소처럼 애플리케이션을 실행하세요.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

**Streamable HTTP**를 사용하여 MCP 클라이언트를 `http://127.0.0.1:8000/mcp`에 연결하세요.

[FastMCP CLI](https://gofastmcp.com/docs/cli/client)로 사용해 볼 수 있습니다. 같은 디렉터리에서 다른 터미널을 열고 사용 가능한 도구 목록을 확인하세요.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

이제 `item=plumbus`로 `get_stock`을 호출하세요.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## API에서 같은 함수 사용하기 { #use-the-same-function-in-your-api }

의존성을 사용하지 않는 간단한 함수라면, 같은 함수를 MCP 도구와 *경로 처리 함수*로 사용할 수 있습니다.

이 예제에서는 `get_stock`에 `@app.get()`을 추가하고, `app.mcp("/assistant")`로 MCP 서버의 경로를 변경합니다.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

이제 브라우저에서 [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock)을 열면 `5`를 확인할 수 있습니다.

MCP 클라이언트에서 도구를 호출하려면 새 URL인 `http://127.0.0.1:8000/assistant`를 사용하세요.

*경로 처리*는 [대화형 API 문서](http://127.0.0.1:8000/docs)에 표시됩니다. MCP 클라이언트는 MCP 서버에서 직접 도구를 검색합니다.

## 의존성과 인증 { #dependencies-and-authentication }

/// warning | 경고

기본적으로 MCP 서버에 접근할 수 있는 사람은 누구나 서버의 도구를 호출할 수 있습니다.

[전역 의존성](dependencies/global-dependencies.md)을 포함한 FastAPI 의존성은 **MCP 도구에 적용되지 않습니다**. 예를 들어, FastAPI 의존성으로 `GET /items/{item}/stock`에 인증을 요구하더라도 MCP 클라이언트는 여전히 `get_stock` 도구를 인증 없이 호출할 수 있습니다.

FastAPI의 `Depends()`만 사용하여 매개변수를 선언하면, FastMCP가 이를 MCP 클라이언트에서 제공할 수 있는 인자로 노출할 수 있습니다. 예를 들어, [현재 사용자를 가져오는](security/get-current-user.md) 의존성에서 이런 일이 발생할 수 있습니다.

///

MCP 서버를 보호하려면 `app.mcp(auth=...)`로 서버를 생성할 때 [FastMCP 인증 제공자](https://gofastmcp.com/docs/servers/auth/authentication)를 전달하세요.

### 같은 의존성 함수 사용하기 { #use-the-same-dependency-function }

[FastMCP에는 자체 `Depends()`가 있습니다](https://gofastmcp.com/docs/servers/dependency-injection). 이를 `MCPDepends`로 임포트하여 같은 `Annotated` 타입에서 FastAPI의 `Depends()`와 함께 사용할 수 있습니다.

예를 들어, `get_inventory()`라는 의존성에서 상점의 재고 정보를 가져올 수 있습니다.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

*경로 처리*를 호출하면 FastAPI는 `Depends(get_inventory)`를 사용합니다. 도구를 호출하면 FastMCP는 `MCPDepends(get_inventory)`를 사용합니다.

두 경우 모두 클라이언트는 `item`만 제공합니다. `get_inventory()`의 반환값은 `stock` 매개변수에 전달됩니다.

의존성에 [하위 의존성](dependencies/sub-dependencies.md)이 있다면, FastAPI와 FastMCP 모두 이를 처리할 수 있는지 확인하세요.

## 더 알아보기 { #learn-more }

`app.mcp()`가 반환하는 서버를 사용하여 **리소스** 및 **프롬프트**와 같은 다른 MCP 기능을 추가할 수 있습니다. 자세한 내용은 [FastMCP 문서](https://gofastmcp.com/docs/servers/server)를 참고하세요.

## 애플리케이션 배포하기 { #deploy-your-app }

다른 FastAPI 애플리케이션과 마찬가지로, MCP 서버를 포함한 [**FastAPI** 애플리케이션을 배포](../deployment/index.md)할 수 있습니다.

공개 도메인에 애플리케이션을 배포한다면, `FASTAPI_PUBLIC_URL`을 애플리케이션의 공개 URL(예: `https://api.example.com`)로 설정하세요. 이렇게 하면 FastMCP가 해당 호스트에 대한 요청을 수락할 수 있습니다.

[FastAPI Cloud](../deployment/fastapicloud.md)에 배포하면 `FASTAPI_PUBLIC_URL`이 자동으로 설정됩니다.
