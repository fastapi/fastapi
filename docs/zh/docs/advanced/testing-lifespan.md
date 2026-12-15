# 测试生命周期依赖项 { #testing-lifespan-dependencies }

要测试使用生命周期依赖项的*路径操作*，请在 `with TestClient(app) as client` 代码块内发送请求。进入代码块时会执行启动逻辑，离开时会执行清理逻辑。

例如，[生命周期依赖项](lifespan.md#share-an-http-client-across-requests)中的 `/version` 和 `/release-notes` 都使用 GitHub。只需覆盖一次共享的 HTTP 客户端，就能使用已知的发布版本离线测试这两个路由。

## 使用固定的 GitHub 响应进行测试 { #test-with-a-fixed-github-response }

为应用的 HTTP 客户端配置一个 `MockTransport`，让它在每次向外发送请求时调用 `github_response()`。该函数返回一个版本号和发布说明均已知的发布版本。

将一个空的 `__init__.py` 和下面的 `test_main.py` 放在 `main.py` 旁边，以便测试从 `.main` 导入应用。

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

运行 `uv run pytest`。FastAPI 会在启动时查找生命周期依赖项，因此测试会在**进入** `with TestClient(app)` **之前**设置 `app.dependency_overrides[github_client]`。在代码块内，两个请求会读取测试发布版本的版本号和发布说明。离开代码块时会关闭共享的 HTTP 客户端。在 `finally` 中移除[依赖项覆盖](testing-dependencies.md)，可为后续测试恢复原始依赖项。

通过 `FastAPI(lifespan=...)` 传入生命周期处理函数的应用，也使用相同的 `with TestClient(app)` 模式。
