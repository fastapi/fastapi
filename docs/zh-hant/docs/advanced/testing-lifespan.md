# 測試生命週期依賴 { #testing-lifespan-dependencies }

若要測試使用生命週期依賴的*路徑操作*，請在 `with TestClient(app) as client` 區塊內發送請求。進入區塊時會執行啟動程序，離開時則會執行清理程序。

例如，[生命週期依賴](lifespan.md#share-an-http-client-across-requests)中的 `/version` 和 `/release-notes` 都會使用 GitHub。只要覆寫共用的 HTTP 用戶端一次，就能使用已知的發行版本離線測試這兩個路由。

## 使用固定的 GitHub 回應進行測試 { #test-with-a-fixed-github-response }

為應用程式的 HTTP 用戶端設定一個 `MockTransport`，讓它針對每個傳出的請求呼叫 `github_response()`。此函式會回傳具有已知版本號碼和版本說明的發行版本。

將空的 `__init__.py` 和下列 `test_main.py` 放在與 `main.py` 相同的目錄中，讓測試可以從 `.main` 匯入應用程式。

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

執行 `uv run pytest`。FastAPI 會在啟動時查找生命週期依賴，因此測試會在**進入 `with TestClient(app)` 之前**設定 `app.dependency_overrides[github_client]`。在區塊內，這兩個請求會讀取測試用發行版本的版本號碼和版本說明。離開區塊時會關閉共用的 HTTP 用戶端。在 `finally` 中移除[依賴覆寫](testing-dependencies.md)，即可還原原始依賴，供後續測試使用。

透過 `FastAPI(lifespan=...)` 傳入生命週期處理函式的應用程式，也使用相同的 `with TestClient(app)` 模式。
