# 請求主體大小限制 { #request-body-limits }

假設你的應用程式會接收小型 JSON 請求，但你也想讓使用者上傳較大的檔案。

建立 `FastAPI` 應用程式時，你可以設定以位元組為單位的 `max_body_size`。接著，你可以為 `APIRouter` 或單一*路徑操作*設定不同的限制。

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` 使用應用程式的 1 MiB（`1024 * 1024` 位元組）限制。
* `POST /uploads/` 使用路由器的 100 MiB 限制。
* `POST /uploads/small` 有自己的 10 MiB 限制。

## 哪些內容會計入限制？ { #what-counts-toward-the-limit }

此限制適用於**整個請求主體**。如果你在同一個請求中上傳兩個檔案，這兩個檔案、所有表單欄位，以及用來編碼 multipart 表單的位元組，都會計入同一個限制。URL 和請求標頭不屬於主體。

即使用戶端未提供 `Content-Length` 標頭，而是分塊傳送主體，**FastAPI** 仍會計算讀取的位元組數。如果讀取時超出限制，FastAPI 就會停止讀取，並在回應尚未開始傳送的情況下，回傳 HTTP **413 Content Too Large** 回應。

如果你的*路徑操作*自行讀取主體，它可能會在 FastAPI 得知總大小之前就開始執行。例如，如果你將上傳內容以串流方式寫入暫存檔，請先完成讀取，再公開該檔案。

使用 [`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile) 時，檔案可能會隨著大小增加而從記憶體移至磁碟。其內容仍會計入同一個限制。

## 設定路由器的預設值 { #set-a-default-for-a-router }

你也可以將 `max_body_size` 傳給 `include_router()`。被引入的路由器會使用這個預設值，除非它宣告了自己的限制。*路徑操作*則隨時可以宣告自己較小或較大的限制。

如果你將 `max_body_size` 保留為預設值 `None`，它會繼承所屬路由器或應用程式的限制。掛載的應用程式也會以相同方式繼承父應用程式的限制。如果你未在任何地方設定限制，FastAPI 就不會限制主體大小。請使用正整數指定可接受的位元組數，或使用 `0` 表示僅允許空主體。

/// note | 讀取主體的中介軟體

如果你的中介軟體在 FastAPI 選擇*路徑操作*之前讀取主體，該次讀取會套用應用程式的限制。在上面的範例中，呼叫 `await request.body()` 的中介軟體會在 2 MiB 的上傳內容到達允許 100 MiB 的路由器之前，就拒絕該上傳。

如果中介軟體將請求傳給掛載的應用程式，掛載的應用程式所設的限制也會套用於已讀取的位元組。

如果你的中介軟體需要讀取這些上傳內容，請將應用程式的限制設得足夠大，並在需要較小限制的*路徑操作*上個別設定。

///

## 設定表單欄位和檔案的限制 { #set-limits-for-form-fields-and-files }

你可以在 `form_limits` 設定中，為表單欄位和檔案設定限制。

每個設定都會各自繼承，因此你可以在應用程式、路由器、`include_router()` 或單一*路徑操作*上，只覆寫你需要調整的限制。

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` 設定文字欄位的數量上限。預設為 1,000。
* `max_files` 設定 multipart 表單中的檔案數量上限。預設為 1,000。
* `max_part_size` 設定每個文字欄位的大小上限，以位元組為單位。預設為 1 MiB。對於 URL 編碼的表單，Starlette 會將編碼後的名稱和值一起計算。

當 FastAPI 為 `Form`、`File` 或 `UploadFile` 參數解析請求時，會將這些設定傳給 Starlette，這也包含相依性中的參數。超出解析器限制時，會回傳 HTTP 400。請使用 `max_body_size` 限制整個請求的大小，包括上傳的檔案內容。

如果你自行解析表單，請在第一次呼叫 `request.form()` 時傳入你的限制。Starlette 會在該請求上快取解析後的表單。
