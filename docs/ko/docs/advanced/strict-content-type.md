# 엄격한 Content-Type 확인 { #strict-content-type-checking }

기본적으로 **FastAPI**는 `Content-Type` 헤더가 JSON을 나타내는 경우(예: `application/json`)에만 요청 본문을 JSON으로 파싱합니다.

/// warning | Pydantic의 `Json` 타입

요청 데이터에 Pydantic의 `Json` 타입을 사용하지 마세요.

JSON 요청 본문에는 예상하는 타입(예: `Item`)을 직접 선언하세요. 본문 타입을 Pydantic의 `Json[Item]`으로 감싸지 마세요.

이 타입은 검증 과정에서 Pydantic이 문자열이나 바이트에서 JSON을 디코딩하도록 합니다. 이렇게 선언된 엔드포인트는 `strict_content_type=True`인 경우에도 `text/plain`으로 전송된 JSON을 받아들일 수 있습니다.

브라우저는 CORS 사전 요청(preflight) 없이 다른 출처로 일반 텍스트 요청을 보낼 수 있습니다. 브라우저가 요청을 보낸 페이지에서 응답을 읽지 못하도록 막더라도 엔드포인트는 상태를 변경할 수 있습니다.

///

## CSRF 위험 { #csrf-risk }

엄격한 Content-Type 검사는 애플리케이션이 `localhost` 또는 내부 네트워크에서 실행되고 해당 네트워크의 요청을 인증 없이 신뢰하는 경우, **교차 사이트 요청 위조(CSRF)**로부터 JSON 엔드포인트를 보호하는 데 도움이 됩니다.

## 공격 예시 { #example-attack }

로컬 AI 에이전트를 실행하는 방법을 만들었다고 가정해 봅시다.

이 에이전트는 다음 위치에 API를 제공합니다:

```
http://localhost:8000/v1/agents/multivac
```

또한 다음 위치에 프론트엔드가 있습니다:

```
http://localhost:8000
```

/// tip | 팁

두 주소 모두 같은 호스트를 사용합니다.

///

그런 다음 프론트엔드를 통해 AI 에이전트가 여러분을 대신해 작업을 수행하도록 할 수 있습니다.

이는 공개 인터넷이 아니라 **로컬에서** 실행되므로, 여러분은 로컬 네트워크 접근만을 신뢰하고 **별도의 인증을 설정하지 않기로** 합니다.

그 후 사용자는 이를 설치해 로컬에서 실행할 수 있습니다.

그리고 다음과 같은 악성 웹사이트를 열 수 있습니다:

```
https://evilhackers.example.com
```

그 악성 웹사이트가 `Blob` 본문으로 `fetch()`를 사용해 로컬 API로 요청을 보냅니다:

```
http://localhost:8000/v1/agents/multivac
```

이 예시에서 요청에는 `Content-Type` 헤더나 CORS 사전 요청(preflight)을 트리거하는 다른 헤더가 없습니다. 로컬 API는 로컬 네트워크에서의 접근을 신뢰하므로 자격 증명 없이 요청을 받아들입니다.

그러면 악성 웹사이트가 로컬 AI 에이전트로 하여금 사용자의 전 직장 상사에게 화난 메시지를 보내게 하거나... 더 나쁜 일을 시킬 수도 있습니다. 😅

## 공개 인터넷 { #open-internet }

여러분의 애플리케이션이 공개 인터넷에 있다면, '네트워크를 신뢰'하여 누구나 인증 없이 권한 있는 요청을 보내도록 두지는 않을 것입니다.

공격자는 브라우저 상호작용 없이도 스크립트를 실행해 여러분의 API로 요청을 보낼 수 있으므로, 아마 이미 권한이 필요한 엔드포인트는 보호하고 있을 것입니다.

위 예시는 로컬 네트워크가 애플리케이션의 유일한 보호수단이라는 점에 의존합니다.

## Content-Type 없이 요청 허용하기 { #allowing-requests-without-content-type }

만약 `Content-Type` 헤더를 보내지 않는 클라이언트를 지원해야 한다면, `strict_content_type=False`로 설정해 엄격한 검사를 비활성화할 수 있습니다:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

이 설정을 사용하면 `Content-Type` 헤더가 없는 요청도 본문이 JSON으로 파싱됩니다. 이는 이전 버전의 FastAPI와 동일한 동작입니다.

/// note | 참고

이 동작과 설정은 FastAPI 0.132.0에 추가되었습니다.

///
