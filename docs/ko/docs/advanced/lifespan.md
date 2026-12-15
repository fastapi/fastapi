# Lifespan 의존성 { #lifespan-dependencies }

`Depends(your_dependency, scope="lifespan")`를 사용하면 시작 시 리소스를 한 번 생성하고 요청 간에 공유할 수 있습니다. 이를 **lifespan 의존성**이라고 합니다. 이 의존성의 값은 시작부터 종료까지 애플리케이션의 **lifespan** 전체에 걸쳐 사용할 수 있습니다.

의존성은 `def` 또는 `async def`로 작성할 수 있습니다. 리소스에 정리 작업이 필요하지 않다면 `return`으로 반환하세요. 그렇지 않다면 `yield`로 제공하고 `yield` 뒤에 정리 코드를 작성하세요. FastAPI는 종료 시 이 정리 코드를 실행합니다.

다음과 같은 용도로 사용할 수 있습니다:

* 데이터베이스 연결 풀.
* HTTP 클라이언트.
* 머신러닝 모델.

## 요청 간에 HTTP 클라이언트 공유하기 { #share-an-http-client-across-requests }

업데이트 확인기가 최신 FastAPI 버전을 읽고, 사용자는 변경 사항을 읽을 수 있도록 만들고 싶다고 가정해 보겠습니다. `/version`에서 버전을 JSON으로 제공하고, `/release-notes`에서 릴리스 노트를 텍스트로 제공할 수 있습니다. 둘 다 GitHub의 최신 릴리스가 필요합니다. 하나의 HTTP 클라이언트를 공유하면 GitHub에 열린 연결을 재사용할 수 있습니다.

`uv add httpx2`로 HTTP 클라이언트를 설치하세요. 이 예제를 `main.py`로 저장하고 `uv run fastapi dev`를 실행하세요.

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

[`/version`](http://127.0.0.1:8000/version)을 열어 최신 버전을 확인한 다음, [`/release-notes`](http://127.0.0.1:8000/release-notes)를 열어 해당 릴리스에 대해 읽어 보세요.

### 시작 시 실행할 작업 선택하기 { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")`는 FastAPI가 시작 시 `github_client()`를 한 번 호출하도록 합니다. `async with` 블록은 클라이언트를 열고, `yield`는 요청에서 클라이언트를 사용할 수 있게 합니다. 종료 시에는 블록을 빠져나오면서 클라이언트를 닫습니다. [여러 워커 프로세스](../deployment/server-workers.md)를 실행하면 각 워커는 자체 클라이언트를 갖습니다.

Lifespan 의존성 자체도 다른 lifespan 의존성에 의존할 수 있습니다. 여기서 `github_client()`는 GitHub API URL이 필요하므로 `github_api_url`도 `scope="lifespan"`으로 선언합니다. FastAPI는 먼저 URL을 가져와 `github_client()`에 전달합니다.

두 *경로 처리* 모두 `ReleaseDep`를 통해 `get_latest_release()`를 선언합니다. 이 일반 의존성은 공유 클라이언트를 사용해 요청마다 릴리스를 가져오므로, 애플리케이션을 다시 시작하지 않아도 새로 게시된 버전이 표시됩니다.

알려진 릴리스로 두 라우트를 테스트하려면 [Lifespan 의존성 테스트하기](testing-lifespan.md)를 참고하세요.

### 애플리케이션 전체에 대한 의존성 실행하기 { #run-a-dependency-for-the-whole-application }

어떤 엔드포인트도 반환값을 필요로 하지 않더라도 시작 시 작업을 실행하고 싶을 때가 있습니다. 예를 들어, [SQL 자습서](../tutorial/sql-databases.md#create-database-tables-on-startup)에서는 테이블을 생성하는 함수를 애플리케이션 의존성으로 등록합니다.

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI는 요청을 처리하기 전에 테이블을 생성합니다. 이 작업에도 정리가 필요하다면 `github_client()`와 같은 방식으로 `yield`를 사용할 수 있습니다.

데이터베이스에 접근할 때는 요청 간에 엔진이나 연결 풀을 공유할 수 있습니다. 각 요청이 자체 트랜잭션을 커밋하거나 롤백할 수 있도록 요청마다 별도의 [데이터베이스 세션](../tutorial/sql-databases.md#create-a-session-dependency)을 제공하세요.

## 포함된 라우터와 마운트된 애플리케이션 { #included-routers-and-mounted-applications }

`app.include_router()`로 추가한 라우트는 메인 애플리케이션에 속합니다. 그중 하나의 라우트만 lifespan 의존성을 사용하더라도 FastAPI는 애플리케이션이 시작될 때 해당 의존성을 초기화합니다.

[마운트된 하위 애플리케이션](sub-applications.md)은 자체 lifespan을 갖습니다. 메인 애플리케이션을 시작하면 메인 애플리케이션의 lifespan만 실행됩니다.

## Lifespan 컨텍스트 매니저 사용하기 { #use-a-lifespan-context-manager }

FastAPI의 시작 및 종료 로직에는 위에서 설명한 [lifespan 의존성](#share-an-http-client-across-requests)을 사용하는 것이 권장됩니다. 이를 통해 *경로 처리*와 다른 의존성이 `Depends()`를 사용하여 시작 시 생성한 리소스에 접근할 수 있습니다.

FastAPI는 Starlette의 저수준 lifespan 인터페이스도 지원합니다. 이미 lifespan 핸들러가 있거나 라이브러리에서 제공하는 핸들러가 있다면, 해당 함수를 `FastAPI(lifespan=...)`에 직접 전달할 수 있습니다. 아래 예제에서는 `@asynccontextmanager`를 사용하여 `yield`가 있는 비동기 함수로 핸들러를 작성합니다.

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

이 예제에서 `yield` 앞의 코드는 `/predict`에서 모델을 사용할 수 있게 합니다. `yield` 뒤의 코드는 애플리케이션이 종료될 때 모델을 정리합니다.

이 예제를 lifespan 의존성으로 변환하려면 `@asynccontextmanager`와 사용하지 않는 `app` 매개변수를 제거하세요. 그런 다음 함수를 [애플리케이션 의존성](#run-a-dependency-for-the-whole-application)으로 등록하세요.

## 대체 이벤트 (사용 중단됨) { #alternative-events-deprecated }

`@app.on_event("startup")`과 `@app.on_event("shutdown")` 데코레이터는 사용 중단되었습니다. 두 이벤트 핸들러에 나뉜 설정 및 정리 작업을 하나의 lifespan 의존성으로 옮기려면, 설정 코드를 `yield` 앞에, 정리 코드를 그 뒤에 배치하세요. `FastAPI()`에 `lifespan` 핸들러를 전달하면 FastAPI는 사용 중단된 이벤트 핸들러를 건너뜁니다.

## 기술 세부사항 { #technical-details }

애플리케이션 시작과 종료는 [ASGI Lifespan 프로토콜](https://asgi.readthedocs.io/en/latest/specs/lifespan.html)의 일부입니다. [Starlette의 lifespan 핸들러](https://starlette.dev/lifespan/)에 대해서도 더 자세히 읽어 볼 수 있습니다.
