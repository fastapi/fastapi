# Testing Lifespan Dependencies { #testing-lifespan-dependencies }

To test a *path operation* that uses a lifespan dependency, make the request inside `with TestClient(app) as client`. Entering the block runs startup. Leaving it runs cleanup.

For example, use the catalog app from [Lifespan Dependencies](lifespan.md#share-a-connection-across-requests). Put an empty `__init__.py` and the following `test_main.py` next to `main.py` so the test can import the app from `.main`.

{* ../../docs_src/events/catalog/test_main.py ln[3:12] hl[9:12] *}

Run `uv run pytest`. When the test requests `/items/1`, the catalog already contains Coffee. When the test leaves the block, the app closes the database connection.

## Use a test database { #use-a-test-database }

Suppose you want to test the same endpoint with a different catalog. Add a test that supplies its own connection with a single item, Cocoa.

FastAPI looks up lifespan dependencies at startup, so set `app.dependency_overrides[get_connection]` **before entering** `with TestClient(app)`. Remove the override in a `finally` block so later tests use the original connection dependency even if an assertion fails.

{* ../../docs_src/events/catalog/test_main.py ln[1:5,15:32] hl[25,27,32] *}

The endpoint reads Cocoa from the test database, and FastAPI closes the test connection on leaving the block. You can use the same technique for other [dependency overrides](testing-dependencies.md).

Apps that pass a lifespan handler to `FastAPI(lifespan=...)` use the same `with TestClient(app)` pattern.
