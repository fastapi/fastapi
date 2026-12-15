# 生命周期依赖项 { #lifespan-dependencies }

使用 `Depends(your_dependency, scope="lifespan")` 可以在启动时创建一次资源，并在请求之间共享它。这就是**生命周期依赖项**。它的值在应用的整个**生命周期**中都可用，从启动一直到关闭。

你可以用 `def` 或 `async def` 编写依赖项。如果资源不需要清理，就用 `return` 返回它。否则，用 `yield` 返回它，并将清理代码放在 `yield` 之后。FastAPI 会在关闭时执行这些清理代码。

一些使用场景包括：

* 数据库连接池。
* HTTP 客户端。
* 机器学习模型。

## 在请求之间共享 HTTP 客户端 { #share-an-http-client-across-requests }

假设你希望更新检查器能够读取最新的 FastAPI 版本，也希望用户能查看更新内容。你可以在 `/version` 以 JSON 格式提供版本信息，在 `/release-notes` 以文本格式提供发行说明。两者都需要从 GitHub 获取最新的发行版本。共享一个 HTTP 客户端可以让它们复用已建立的 GitHub 连接。

使用 `uv add httpx2` 安装 HTTP 客户端。将此示例保存为 `main.py`，然后运行 `uv run fastapi dev`。

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

打开 [`/version`](http://127.0.0.1:8000/version) 查看最新版本，然后打开 [`/release-notes`](http://127.0.0.1:8000/release-notes) 阅读该版本的发行说明。

### 选择启动时运行的内容 { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` 告诉 FastAPI 在启动时调用一次 `github_client()`。`async with` 代码块打开客户端，`yield` 使其可供请求使用。关闭时，代码块退出并关闭客户端。如果你运行[多个工作进程](../deployment/server-workers.md)，每个工作进程都会有自己的客户端。

生命周期依赖项本身也可以依赖其他生命周期依赖项。这里，`github_client()` 需要 GitHub API URL，因此它也用 `scope="lifespan"` 声明了 `github_api_url`。FastAPI 会先获取 URL，再将其传给 `github_client()`。

两个*路径操作*都通过 `ReleaseDep` 声明了 `get_latest_release()`。这个普通依赖项使用共享客户端，在每次请求时获取发行版本，因此无需重启应用就能看到新发布的版本。

要使用已知的发行版本测试这两个路由，请参阅[测试生命周期依赖项](testing-lifespan.md)。

### 为整个应用运行依赖项 { #run-a-dependency-for-the-whole-application }

有时，即使没有端点需要某个任务的返回值，你也希望在启动时运行它。例如，[SQL 教程](../tutorial/sql-databases.md#create-database-tables-on-startup)将创建表的函数注册为应用级依赖项。

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI 会在处理请求之前创建表。如果该任务也需要清理，它可以像 `github_client()` 一样使用 `yield`。

访问数据库时，你可以在请求之间共享引擎或连接池。为每个请求提供独立的[数据库会话](../tutorial/sql-databases.md#create-a-session-dependency)，以便它提交或回滚自己的事务。

## 包含的路由器和挂载的应用 { #included-routers-and-mounted-applications }

通过 `app.include_router()` 添加的路由属于主应用。即使其中只有一个路由使用了某个生命周期依赖项，FastAPI 也会在应用启动时初始化它。

[挂载的子应用](sub-applications.md)有自己的生命周期。启动主应用只会运行主应用的生命周期。

## 使用生命周期上下文管理器 { #use-a-lifespan-context-manager }

对于 FastAPI 中的启动和关闭逻辑，建议使用上文介绍的[生命周期依赖项](#share-an-http-client-across-requests)。它们让你的*路径操作*和其他依赖项能够通过 `Depends()` 使用启动时创建的资源。

FastAPI 也支持 Starlette 的底层生命周期接口。如果你已有生命周期处理函数，或者某个库提供了这样的函数，可以将该函数直接传给 `FastAPI(lifespan=...)`。在下面的示例中，`@asynccontextmanager` 允许你将处理函数编写为带有 `yield` 的异步函数。

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

在这个示例中，`yield` 之前的代码使模型可供 `/predict` 使用。`yield` 之后的代码会在应用关闭时清理模型。

要将此示例转换为生命周期依赖项，请移除 `@asynccontextmanager` 和未使用的 `app` 参数。然后将该函数注册为[应用级依赖项](#run-a-dependency-for-the-whole-application)。

## 备选事件方式（已弃用） { #alternative-events-deprecated }

`@app.on_event("startup")` 和 `@app.on_event("shutdown")` 装饰器已弃用。要将两个事件处理函数中的初始化和清理逻辑迁移到一个生命周期依赖项中，请将初始化代码放在 `yield` 之前，清理代码放在它之后。如果你向 `FastAPI()` 传入 `lifespan` 处理函数，FastAPI 会跳过已弃用的事件处理函数。

## 技术细节 { #technical-details }

应用的启动和关闭是 [ASGI 生命周期协议](https://asgi.readthedocs.io/en/latest/specs/lifespan.html)的一部分。你还可以进一步了解 [Starlette 中的生命周期处理函数](https://starlette.dev/lifespan/)。
