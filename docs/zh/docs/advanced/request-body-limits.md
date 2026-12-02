# 请求体大小限制 { #request-body-limits }

假设你的应用接收小型 JSON 请求，但你也希望允许用户上传较大的文件。

创建 `FastAPI` 应用时，你可以设置 `max_body_size`，单位为字节。然后，你可以为 `APIRouter` 或单个*路径操作*设置不同的限制。

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` 使用应用的限制，即 1 MiB（`1024 * 1024` 字节）。
* `POST /uploads/` 使用路由器的限制，即 100 MiB。
* `POST /uploads/small` 有自己的限制，即 10 MiB。

## 哪些内容计入限制？ { #what-counts-toward-the-limit }

限制适用于**整个请求体**。如果你在同一个请求中上传两个文件，这两个文件、所有表单字段以及编码 multipart 表单所用的字节都会计入同一个限制。URL 和请求头不属于请求体。

即使客户端分块发送请求体且不带 `Content-Length` 请求头，**FastAPI** 也会统计读取的字节数。如果读取时超过限制，FastAPI 会停止读取，并在尚未开始发送响应时返回 HTTP **413 Content Too Large** 响应。

如果你的*路径操作*自行读取请求体，它可能在 FastAPI 知道总大小之前就开始运行。例如，如果你将上传内容以流式方式写入临时文件，请在读取完成后再发布该文件。

使用 [`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile) 时，文件可能随着大小增加而从内存转存到磁盘。其内容仍会计入同一个限制。

## 为路由器设置默认值 { #set-a-default-for-a-router }

你也可以向 `include_router()` 传递 `max_body_size`。被包含的路由器会使用该默认值，除非它声明了自己的限制。*路径操作*始终可以声明更小或更大的独立限制。

如果将 `max_body_size` 保持为默认值 `None`，它会继承所属路由器或应用的限制。挂载的应用也会以同样的方式继承父应用的限制。如果你没有在任何地方设置限制，FastAPI 就不会限制请求体大小。使用正整数指定字节数，或使用 `0` 仅允许空请求体。

/// note | 读取请求体的中间件

如果中间件在 FastAPI 选择*路径操作*之前读取请求体，该次读取会受到应用级别的限制。在上面的示例中，调用 `await request.body()` 的中间件会在一个 2 MiB 的上传请求到达允许 100 MiB 的路由器之前就拒绝它。

如果中间件将请求传递给挂载的应用，该应用的限制也适用于已经读取的字节。

如果你的中间件需要读取这些上传内容，请将应用的限制设置得足够大，并为需要较小限制的*路径操作*单独设置限制。

///

## 设置表单字段和文件限制 { #set-limits-for-form-fields-and-files }

你可以在 `form_limits` 配置中设置表单字段和文件的限制。

每项设置都独立继承，因此你可以在应用、路由器、`include_router()` 或单个*路径操作*上仅覆盖所需的限制。

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` 设置文本字段的最大数量。默认值为 1,000。
* `max_files` 设置 multipart 表单中文件的最大数量。默认值为 1,000。
* `max_part_size` 设置每个文本字段的最大大小，单位为字节。默认值为 1 MiB。对于 URL 编码的表单，Starlette 会将编码后的字段名和值一起计算。

FastAPI 在为 `Form`、`File` 或 `UploadFile` 参数解析请求时，会将这些设置传递给 Starlette，这也包括依赖项中的参数。超出解析器限制会返回 HTTP 400。使用 `max_body_size` 可以限制整个请求体，包括上传文件的内容。

如果你自行解析表单，请在首次调用 `request.form()` 时传入限制。Starlette 会在该请求上缓存解析后的表单。
