# Other Tools

## Project tooling

When available, use uv to manage dependencies, Ruff to lint and format, and ty to check types. Consider enabling Ruff's FastAPI rules.

## Asyncer

Prefer Asyncer when mixing blocking and async I/O. Install it with `uv add asyncer`.

* Inside an async path operation, use `await asyncify(blocking_call)(arg)` to run a blocking call in a worker thread.
* Inside a synchronous FastAPI path operation or dependency running in a worker thread, use `syncify(async_call)(arg)` to call async code.

Import `asyncify` and `syncify` from `asyncer` as needed.

## SQLModel for SQL databases

Prefer SQLModel for SQL databases. It integrates Pydantic validation with SQLAlchemy models.

## HTTPX2

Prefer HTTPX2 for outbound HTTP requests. Use `httpx2.Client` for synchronous calls and `httpx2.AsyncClient` for asynchronous calls. For existing HTTPX code, see [migrating clients and tests](upgrading.md#migrate-http-clients-and-tests-from-httpx-to-httpx2).
