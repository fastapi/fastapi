# Lifespan 의존성 테스트하기 { #testing-lifespan-dependencies }

Lifespan 의존성을 사용하는 *경로 처리*를 테스트하려면 `with TestClient(app) as client` 블록 안에서 요청을 보내세요. 블록에 진입하면 시작 로직이 실행되고, 블록을 벗어나면 정리 로직이 실행됩니다.

예를 들어, [Lifespan 의존성](lifespan.md#share-an-http-client-across-requests)의 `/version`과 `/release-notes`는 모두 GitHub를 사용합니다. 공유 HTTP 클라이언트를 한 번 오버라이드하면 정해진 릴리스 데이터로 두 경로를 모두 오프라인에서 테스트할 수 있습니다.

## 고정된 GitHub 응답으로 테스트하기 { #test-with-a-fixed-github-response }

애플리케이션의 HTTP 클라이언트에 외부로 보내는 각 요청마다 `github_response()`를 호출하는 `MockTransport`를 설정하세요. 이 함수는 정해진 버전과 릴리스 노트가 담긴 릴리스를 반환합니다.

테스트에서 `.main`으로부터 애플리케이션을 임포트할 수 있도록 `main.py` 옆에 빈 `__init__.py`와 다음 `test_main.py`를 만드세요.

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

`uv run pytest`를 실행하세요. FastAPI는 시작 시 lifespan 의존성을 조회하므로, 테스트에서는 `with TestClient(app)`에 **진입하기 전에** `app.dependency_overrides[github_client]`를 설정합니다. 블록 안에서 두 요청은 테스트용 릴리스의 버전과 릴리스 노트를 읽습니다. 블록을 벗어나면 공유 HTTP 클라이언트가 닫힙니다. `finally`에서 [의존성 오버라이드](testing-dependencies.md)를 제거하면 이후 테스트를 위해 원래 의존성이 복원됩니다.

`FastAPI(lifespan=...)`에 lifespan 핸들러를 전달하는 애플리케이션도 동일한 `with TestClient(app)` 패턴을 사용합니다.
