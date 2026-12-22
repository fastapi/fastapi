# 生命週期相依性 { #lifespan-dependencies }

使用 `Depends(your_dependency, scope="lifespan")`，在啟動時建立一次資源，並在各個請求之間共用。這就是**生命週期相依性**（lifespan dependency）。它的值在應用程式的整個**生命週期**中都可供使用，從啟動直到關閉。

你可以使用 `def` 或 `async def` 撰寫相依性。如果資源不需要清理，就使用 `return` 回傳；否則，使用 `yield` 提供資源，並將清理程式碼放在 `yield` 之後。FastAPI 會在關閉時執行清理。

常見的使用情境包括：

* 資料庫連線池。
* HTTP 用戶端。
* 機器學習模型。

## 在請求之間共用 HTTP 用戶端 { #share-an-http-client-across-requests }

假設你希望更新檢查工具能讀取最新的 FastAPI 版本，也讓使用者能查看變更內容。你可以在 `/version` 以 JSON 提供版本資訊，並在 `/release-notes` 以文字提供版本說明。兩者都需要從 GitHub 取得最新版本資訊。共用一個 HTTP 用戶端，就能重複使用與 GitHub 已建立的連線。

使用 `uv add httpx2` 安裝 HTTP 用戶端。將這個範例儲存為 `main.py`，然後執行 `uv run fastapi dev`。

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

開啟 [`/version`](http://127.0.0.1:8000/version) 查看最新版本，再開啟 [`/release-notes`](http://127.0.0.1:8000/release-notes) 閱讀該版本的說明。

### 選擇啟動時執行的工作 { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` 告訴 FastAPI 在啟動時呼叫一次 `github_client()`。`async with` 區塊會開啟用戶端，而 `yield` 會讓請求可以使用它。關閉時，程式會離開該區塊並關閉用戶端。如果你執行[多個 worker 處理程序](../deployment/server-workers.md)，每個 worker 都會有自己的用戶端。

生命週期相依性本身也可以依賴其他生命週期相依性。在這裡，`github_client()` 需要 GitHub API 的 URL，因此它也使用 `scope="lifespan"` 宣告 `github_api_url`。FastAPI 會先取得 URL，再將它傳給 `github_client()`。

這兩個*路徑操作*都透過 `ReleaseDep` 宣告 `get_latest_release()`。這個一般相依性會在每次請求時使用共用的用戶端取得版本資訊，因此不需要重新啟動應用程式，就能顯示新發布的版本。

若要使用已知的版本資訊測試這兩個路由，請參閱[測試生命週期相依性](testing-lifespan.md)。

### 為整個應用程式執行相依性 { #run-a-dependency-for-the-whole-application }

有時候，即使沒有任何端點需要某項工作的回傳值，你仍希望在啟動時執行它。例如，[SQL 教學](../tutorial/sql-databases.md#create-database-tables-on-startup)會將建立資料表的函式註冊為應用程式相依性。

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI 會在處理請求之前建立資料表。如果這項工作也需要清理，可以像 `github_client()` 一樣使用 `yield`。

存取資料庫時，你可以在請求之間共用引擎或連線池。讓每個請求都有自己的[資料庫工作階段](../tutorial/sql-databases.md#create-a-session-dependency)，以便各自提交或回復自己的交易。

## 納入的路由器與掛載的應用程式 { #included-routers-and-mounted-applications }

透過 `app.include_router()` 新增的路由屬於主應用程式。即使這些路由中只有一個使用了生命週期相依性，FastAPI 也會在應用程式啟動時初始化該相依性。

[掛載的子應用程式](sub-applications.md)有自己的生命週期。啟動主應用程式時，只會執行主應用程式的生命週期。

## 使用生命週期上下文管理器 { #use-a-lifespan-context-manager }

對於 FastAPI 的啟動與關閉邏輯，建議使用上述的[生命週期相依性](#share-an-http-client-across-requests)。它們讓你的*路徑操作*和其他相依性能透過 `Depends()` 使用在啟動時建立的資源。

FastAPI 也支援 Starlette 較底層的生命週期介面。如果你已經有生命週期處理函式，或使用的函式庫提供了這種函式，就可以將該函式直接傳給 `FastAPI(lifespan=...)`。在以下範例中，`@asynccontextmanager` 讓你能將處理函式寫成使用 `yield` 的非同步函式。

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

在這個範例中，`yield` 之前的程式碼讓 `/predict` 可以使用模型。`yield` 之後的程式碼則會在應用程式關閉時清除模型。

若要將這個範例轉換為生命週期相依性，請移除 `@asynccontextmanager` 和未使用的 `app` 參數，然後將該函式註冊為[應用程式相依性](#run-a-dependency-for-the-whole-application)。

## 替代事件方式（已棄用） { #alternative-events-deprecated }

`@app.on_event("startup")` 和 `@app.on_event("shutdown")` 裝飾器已棄用。若要將初始化與清理邏輯從兩個事件處理函式移至單一生命週期相依性，請將初始化程式碼放在 `yield` 之前，清理程式碼放在其後。如果你將 `lifespan` 處理函式傳給 `FastAPI()`，FastAPI 就會略過已棄用的事件處理函式。

## 技術細節 { #technical-details }

應用程式的啟動與關閉是 [ASGI 生命週期協定](https://asgi.readthedocs.io/en/latest/specs/lifespan.html)的一部分。你也可以進一步閱讀 [Starlette 的生命週期處理函式](https://starlette.dev/lifespan/)。
