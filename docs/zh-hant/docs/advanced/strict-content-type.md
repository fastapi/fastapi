# 嚴格的 Content-Type 檢查 { #strict-content-type-checking }

預設情況下，**FastAPI** 只有在 `Content-Type` 標頭指明內容為 JSON（例如 `application/json`）時，才會將請求主體解析為 JSON。

/// warning | Pydantic 的 `Json` 型別

避免對請求資料使用 Pydantic 的 `Json` 型別。

對於 JSON 請求主體，請直接宣告你預期的型別，例如 `Item`。不要將主體型別包在 Pydantic 的 `Json[Item]` 中。

該型別會要求 Pydantic 在驗證期間，從字串或位元組解碼 JSON。以這種方式宣告的端點，即使設定了 `strict_content_type=True`，仍可接受以 `text/plain` 傳送的 JSON。

瀏覽器可以跨來源傳送純文字請求，而不進行 CORS 預檢。即使瀏覽器阻止發送請求的頁面讀取回應，端點仍可能變更狀態。

///

## CSRF 風險 { #csrf-risk }

當應用在 `localhost` 或內部網路上執行，且未經身分驗證就信任來自該網路的請求時，嚴格的 Content-Type 檢查有助於保護 JSON 端點，防範**跨站請求偽造（CSRF）**。

## 攻擊範例 { #example-attack }

假設你打造了一個在本機執行 AI 代理（AI agent）的方法。

它提供一個 API：

```
http://localhost:8000/v1/agents/multivac
```

同時也有一個前端：

```
http://localhost:8000
```

/// tip | 提示

請注意兩者的主機（host）相同。

///

接著你可以透過前端讓 AI 代理代你執行動作。

由於它**在本機執行**、而非公開的網際網路上，你決定**不設定任何身分驗證**，只信任對本機網路的存取。

然後你的某位使用者可能安裝並在本機執行它。

接著他可能打開一個惡意網站，例如：

```
https://evilhackers.example.com
```

該惡意網站會使用 `fetch()` 並以 `Blob` 作為 body，向本機的 API 發送請求：

```
http://localhost:8000/v1/agents/multivac
```

在這個範例中，請求沒有 `Content-Type` 標頭，也沒有其他會觸發 CORS 預檢的標頭。本機 API 因為信任來自本機網路的存取，所以會接受不含憑證的請求。

接著，惡意網站就能讓本機的 AI 代理替使用者向前老闆發飆傳訊... 或做更糟的事。😅

## 公開的網際網路 { #open-internet }

如果你的應用部署在公開的網際網路上，你不會「信任網路」而允許任何人在未經身分驗證的情況下發送具權限的請求。

攻擊者可以直接執行腳本向你的 API 發送請求，無需透過瀏覽器互動，因此你多半已經對任何具權限的端點做了防護。

上述範例的前提是，本機網路是應用唯一的保護。

## 允許沒有 Content-Type 的請求 { #allowing-requests-without-content-type }

若你需要支援未送出 `Content-Type` 標頭的客戶端，可以設定 `strict_content_type=False` 以停用嚴格檢查：

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

啟用此設定後，缺少 `Content-Type` 標頭的請求會將其主體解析為 JSON，這與舊版 FastAPI 的行為相同。

/// note | 注意

此行為與設定新增於 FastAPI 0.132.0。

///
