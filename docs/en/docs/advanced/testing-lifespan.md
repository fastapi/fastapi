# Testing Lifespan Dependencies { #testing-lifespan-dependencies }

To test a *path operation* that uses a lifespan dependency, make the request inside `with TestClient(app) as client`. Entering the block runs startup. Leaving it runs cleanup.

For example, `/version` and `/release-notes` from [Lifespan Dependencies](lifespan.md#share-an-http-client-across-requests) both use GitHub. Override the shared HTTP client once to test both routes offline with a known release.

## Test with a fixed GitHub response { #test-with-a-fixed-github-response }

Give the app's HTTP client a `MockTransport` that calls `github_response()` for each outgoing request. The function returns a release with a known version and release notes.

Put an empty `__init__.py` and the following `test_main.py` next to `main.py` so the test can import the app from `.main`.

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

Run `uv run pytest`. FastAPI looks up lifespan dependencies at startup, so the test sets `app.dependency_overrides[github_client]` **before entering** `with TestClient(app)`. Inside the block, the two requests read the version and notes from the test release. Leaving the block closes the shared HTTP client. Removing the [dependency override](testing-dependencies.md) in `finally` restores the original dependency for later tests.

Apps that pass a lifespan handler to `FastAPI(lifespan=...)` use the same `with TestClient(app)` pattern.
