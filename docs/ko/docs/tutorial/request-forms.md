# 폼 데이터 { #form-data }


JSON 대신 폼 필드를 받아야 하는 경우 `Form`을 사용할 수 있습니다.

/// note | 참고

폼을 사용하려면, 먼저 [`python-multipart`](https://github.com/Kludex/python-multipart)를 설치하세요.

프로젝트에 추가하세요:

```console
$ uv add python-multipart
```

///

## `Form` 임포트하기 { #import-form }

`fastapi`에서 `Form`을 임포트합니다:

{* ../../docs_src/request_forms/tutorial001.py hl[3] *}

## `Form` 매개변수 정의하기 { #define-form-parameters }

`Body` 또는 `Query`와 동일한 방식으로 폼 매개변수를 만듭니다:

{* ../../docs_src/request_forms/tutorial001.py hl[9] *}

예를 들어, OAuth2 사양을 사용할 수 있는 방법 중 하나("패스워드 플로우"라고 함)로 `username`과 `password`를 폼 필드로 보내야 합니다.

<dfn title="사양">사양</dfn>에서는 필드 이름이 `username` 및 `password`로 정확하게 명명되어야 하고, JSON이 아닌 폼 필드로 전송해야 합니다.

`Form`을 사용하면 유효성 검사, 예제, 별칭(예: `username` 대신 `user-name`) 등을 포함하여 `Body`(및 `Query`, `Path`, `Cookie`)와 동일한 구성을 선언할 수 있습니다.

/// note | 참고

`Form`은 `Body`에서 직접 상속되는 클래스입니다.

///

/// tip | 팁

폼 본문을 선언할 때는 `Form`을 명시적으로 사용해야 합니다. 그렇지 않으면 매개변수가 쿼리 매개변수나 본문(JSON) 매개변수로 해석됩니다.

///

## 불리언 폼 필드 { #boolean-form-fields }

브라우저는 HTML 폼을 전송할 때 선택하지 않은 체크박스를 생략합니다. 선택하지 않았을 때 `False`를 받으려면, 기본값이 `False`인 불리언 폼 매개변수를 선언하세요:

{* ../../docs_src/request_forms/tutorial002.py hl[9] *}

선택한 체크박스는 자신의 값을 전송하며, 기본값은 `"on"`입니다. **FastAPI**는 `"on"`을 `True`로 처리합니다.

## "폼 필드"에 대해 { #about-form-fields }

HTML 폼(`<form></form>`)이 데이터를 서버로 보내는 방식은 일반적으로 해당 데이터에 대해 "특수" 인코딩을 사용하며, 이는 JSON과 다릅니다.

**FastAPI**는 JSON 대신 올바른 위치에서 해당 데이터를 읽습니다.

/// warning | 폼 필드의 `Json`

JSON을 포함하는 폼 필드도 여전히 폼 데이터입니다. Pydantic의 `Json[Item]`으로 필드를 선언하면, **FastAPI**가 폼을 읽은 후 Pydantic이 해당 필드의 텍스트를 파싱합니다. 브라우저는 CORS 사전 요청 없이 다른 출처에서 폼을 전송할 수 있습니다.

폼 필드에서 Pydantic의 `Json`이 필요한 경우는 드물며, 여기서는 사용을 권장하지 않습니다. 폼을 전송하여 데이터가 변경된다면, 애플리케이션이 사이트 간 요청 위조(CSRF)를 어떻게 방지하는지 고려하세요.

///

/// note | 기술 세부사항

폼의 데이터는 일반적으로 "미디어 유형(media type)" `application/x-www-form-urlencoded`를 사용하여 인코딩합니다.

그러나 폼에 파일이 포함된 경우, `multipart/form-data`로 인코딩합니다. 다음 장에서 파일 처리에 대해 읽을 겁니다.

`Form(media_type="multipart/form-data")`을 사용하면 OpenAPI에서 멀티파트 폼으로 설명할 수 있습니다. 폼 매개변수나 모델을 함께 사용할 때는 한 매개변수에만 설정해도 충분합니다.

이러한 인코딩 및 폼 필드에 대해 더 읽고 싶다면, [`POST`에 대한 <abbr title="Mozilla Developer Network - 모질라 개발자 네트워크">MDN</abbr> 웹 문서를 참조하세요](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/POST).

///

/// warning | 경고

*경로 처리*에서 여러 `Form` 매개변수를 선언할 수 있지만, JSON으로 수신할 것으로 예상되는 `Body` 필드와 함께 선언할 수 없습니다. 요청 본문은 `application/json` 대신에 `application/x-www-form-urlencoded`를 사용하여 인코딩되기 때문입니다.

이는 **FastAPI**의 제한 사항이 아니며 HTTP 프로토콜의 일부입니다.

///

## 요약 { #recap }

폼 데이터 입력 매개변수를 선언하려면 `Form`을 사용하세요.
