# 严格的 Content-Type 检查 { #strict-content-type-checking }

默认情况下，**FastAPI** 仅在 `Content-Type` 头指明 JSON（例如 `application/json`）时，才将请求体解析为 JSON。

/// warning | Pydantic 的 `Json` 类型

避免将 Pydantic 的 `Json` 类型用于请求数据。

对于 JSON 请求体，直接声明你期望的类型，例如 `Item`。不要将请求体类型包装为 Pydantic 的 `Json[Item]`。

该类型会让 Pydantic 在验证时从字符串或字节中解码 JSON。以这种方式声明的端点即使设置了 `strict_content_type=True`，也能接受以 `text/plain` 发送的 JSON。

浏览器可以在不进行 CORS 预检的情况下跨源发送纯文本请求。即使浏览器阻止发送请求的页面读取响应，该端点仍可能改变状态。

///

## CSRF 风险 { #csrf-risk }

当应用运行在 `localhost` 或内网中，并且无需认证就信任来自该网络的请求时，严格的 Content-Type 检查有助于保护 JSON 端点免受**跨站请求伪造（CSRF）**攻击。

## 攻击示例 { #example-attack }

假设你构建了一个本地运行的 AI 代理。

它提供了一个 API，地址为

```
http://localhost:8000/v1/agents/multivac
```

另有一个前端，地址为

```
http://localhost:8000
```

/// tip | 提示

注意它们的主机相同。

///

之后，你可以通过前端让该 AI 代理替你执行操作。

由于它在**本地**运行、而非暴露在开放的互联网，你决定**不配置任何认证**，只信任对本地网络的访问。

于是，你的某位用户安装并在本地运行了它。

然后他（她）可能会打开一个恶意网站，例如

```
https://evilhackers.example.com
```

该恶意网站使用 `fetch()` 携带 `Blob` 作为 body，向本地 API 发送请求，地址为

```
http://localhost:8000/v1/agents/multivac
```

在此示例中，请求没有 `Content-Type` 头，也没有其他会触发 CORS 预检的头。本地 API 接受不带凭据的请求，因为它信任来自本地网络的访问。

于是，该恶意网站就可能让本地 AI 代理替用户向前老板发送愤怒消息...甚至更糟。😅

## 开放的互联网 { #open-internet }

如果你的应用部署在开放的互联网，你不会“信任网络”，也不会允许任何人不经认证就发送特权请求。

攻击者完全可以直接运行脚本向你的 API 发送请求，无需借助浏览器交互，因此你很可能已经对任何特权端点做好了安全防护。

上面的示例依赖于一个前提：本地网络是应用唯一的保护措施。

## 允许无 Content-Type 的请求 { #allowing-requests-without-content-type }

如果你需要兼容不发送 `Content-Type` 头的客户端，可以通过设置 `strict_content_type=False` 来关闭严格检查：

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

启用该设置后，缺少 `Content-Type` 头的请求其请求体也会按 JSON 解析，这与旧版本 FastAPI 的行为一致。

/// note | 注意

此行为和配置在 FastAPI 0.132.0 中新增。

///
