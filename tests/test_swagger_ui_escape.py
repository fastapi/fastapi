from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html


def test_init_oauth_html_chars_are_escaped():
    xss_payload = "Evil</script><script>alert(1)</script>"
    html = get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="Test",
        init_oauth={"appName": xss_payload},
    )
    body = bytes(html.body).decode()

    assert "</script><script>" not in body
    assert "\\u003c/script\\u003e\\u003cscript\\u003e" in body


def test_swagger_ui_parameters_html_chars_are_escaped():
    html = get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="Test",
        swagger_ui_parameters={"customKey": "<img src=x onerror=alert(1)>"},
    )
    body = bytes(html.body).decode()
    assert "<img src=x onerror=alert(1)>" not in body
    assert "\\u003cimg" in body


def test_normal_init_oauth_still_works():
    html = get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="Test",
        init_oauth={"clientId": "my-client", "appName": "My App"},
    )
    body = bytes(html.body).decode()
    assert '"clientId": "my-client"' in body
    assert '"appName": "My App"' in body
    assert "ui.initOAuth" in body


def test_swagger_ui_title_and_urls_are_escaped():
    html = get_swagger_ui_html(
        openapi_url="/openapi.json',x:'</script><script>alert(1)</script>",
        title="<script>alert(1)</script>",
        swagger_js_url='https://example.com/a.js" onload="alert(1)',
        oauth2_redirect_url="/docs/oauth2-redirect'</script>",
    )
    body = bytes(html.body).decode()
    assert "<script>alert(1)</script>" not in body
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in body
    assert 'onload="alert(1)' not in body
    assert "\\u003c/script\\u003e" in body
    assert "/openapi.json\\'" in body


def test_redoc_html_title_and_urls_are_escaped():
    html = get_redoc_html(
        openapi_url='/openapi.json"><script>alert(1)</script>',
        title="<script>alert(1)</script>",
        redoc_js_url='https://example.com/redoc.js" onload="alert(1)',
    )
    body = bytes(html.body).decode()
    assert "<script>alert(1)</script>" not in body
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in body
    assert 'onload="alert(1)' not in body
