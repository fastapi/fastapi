# Lifespan Dependencies { #lifespan-dependencies }

Use `Depends(your_dependency, scope="lifespan")` to create a resource once at startup and share it across requests. This is a **lifespan dependency**. Its value stays available throughout the application's **lifespan**, from startup to shutdown.

You can write the dependency with `def` or `async def`. If the resource needs no cleanup, `return` it. Otherwise, `yield` it and put the cleanup after `yield`. FastAPI runs that cleanup at shutdown.

Some use cases include:

* Database connection pools.
* HTTP clients.
* Machine Learning models.

## Share a connection across requests { #share-a-connection-across-requests }

Suppose you want to serve a catalog from an in-memory SQLite database. SQLite keeps the catalog as long as its connection stays open, so you want to open one connection and reuse it for every item lookup.

Use `Depends(get_connection, scope="lifespan")` to open the connection before the first request. Save this example as `main.py` and run `uv run fastapi dev`.

{* ../../docs_src/events/catalog/main.py hl[29,31,34] *}

Open [http://127.0.0.1:8000/items/1](http://127.0.0.1:8000/items/1). You'll get `{"name": "Coffee"}`. Open [http://127.0.0.1:8000/items/2](http://127.0.0.1:8000/items/2) and you'll get `{"name": "Tea"}` from the same database.

### Choose what runs at startup { #choose-what-runs-at-startup }

FastAPI calls `get_connection()` once at startup. The code before `yield` opens the database and fills the catalog. Each request gets the connection that the dependency yielded. When you stop the app, FastAPI runs the `finally` block and closes the connection. If you run [multiple worker processes](../deployment/server-workers.md), each worker opens and closes its own connection.

A lifespan dependency can itself depend on other lifespan dependencies. Here, `get_connection()` needs the database settings, so it declares `get_settings` with `scope="lifespan"` too. FastAPI loads the settings first and passes them to `get_connection()`.

The item ID comes from the URL. Keep that part in a regular dependency like `get_item()`, which runs for each request with its item ID and the shared connection.

To make a request against this catalog in a test, see [Testing Lifespan Dependencies](testing-lifespan.md).

### Run a dependency for the whole application { #run-a-dependency-for-the-whole-application }

Sometimes you want to run a task at startup even if no endpoint needs its return value. For example, the [SQL tutorial](../tutorial/sql-databases.md#create-database-tables-on-startup) registers the function that creates the tables as an application dependency.

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI creates the tables before serving requests. If the task also needs cleanup, it can use `yield` the same way as `get_connection()`.

## Included routers and mounted applications { #included-routers-and-mounted-applications }

Routes you add with `app.include_router()` belong to the main application. Even if only one of those routes uses a lifespan dependency, FastAPI initializes it when the application starts.

A [mounted sub-application](sub-applications.md) has its own lifespan. Starting the main application runs only the main application's lifespan.

## Use a lifespan context manager { #use-a-lifespan-context-manager }

For startup and shutdown logic in FastAPI, it's recommended to use [lifespan dependencies](#share-a-connection-across-requests) as explained above. They let your *path operations* and other dependencies use the resources you create at startup through `Depends()`.

FastAPI also supports Starlette's lower-level lifespan interface. If you already have a lifespan handler, or a library provides one, you can pass that function directly to `FastAPI(lifespan=...)`. In the example below, `@asynccontextmanager` lets you write the handler as an async function with `yield`.

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

In this example, the code before `yield` makes the model available to `/predict`. The code after `yield` clears the models when the app shuts down.

To convert this example to a lifespan dependency, remove `@asynccontextmanager` and the unused `app` parameter. Then register the function as an [application dependency](#run-a-dependency-for-the-whole-application).

## Alternative Events (deprecated) { #alternative-events-deprecated }

The `@app.on_event("startup")` and `@app.on_event("shutdown")` decorators are deprecated. To move setup and cleanup from two event handlers into one lifespan dependency, put setup before `yield` and cleanup after it. If you pass a `lifespan` handler to `FastAPI()`, FastAPI skips the deprecated event handlers.

## Technical Details { #technical-details }

Application startup and shutdown are part of the [ASGI Lifespan Protocol](https://asgi.readthedocs.io/en/latest/specs/lifespan.html). You can also read more about [lifespan handlers in Starlette](https://starlette.dev/lifespan/).
