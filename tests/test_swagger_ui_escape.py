from fastapi.openapi.docs import get_swagger_ui_html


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
        openapi_url="/openapi.json',</script><script>",
        title="<title>Bad</title>",
        swagger_js_url='https://example.com/a.js" onload="x',
        swagger_css_url='https://example.com/a.css" onload="x',
        swagger_favicon_url='https://example.com/a.ico" onload="x',
        oauth2_redirect_url="/oauth2',</script><script>",
    )
    body = bytes(html.body).decode()
    assert "</script><script>" not in body
    assert "<title>Bad</title>" not in body
    assert 'onload="x' not in body
    assert "&lt;title&gt;Bad&lt;/title&gt;" in body
    assert "\\u003c/script\\u003e\\u003cscript\\u003e" in body


def test_redoc_title_and_urls_are_escaped():
    from fastapi.openapi.docs import get_redoc_html

    html = get_redoc_html(
        openapi_url='/openapi.json"><script>',
        title="Bad</title><script>",
        redoc_js_url='https://example.com/redoc.js"><script>',
        redoc_favicon_url='https://example.com/fav.ico"><script>',
    )
    body = bytes(html.body).decode()
    assert "</title><script>" not in body
    assert '"><script>' not in body
    assert "&lt;/title&gt;&lt;script&gt;" in body
