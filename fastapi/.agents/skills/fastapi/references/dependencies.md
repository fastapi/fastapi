# Dependency Injection

Use dependencies for shared request logic, authentication, and resources that need acquisition or cleanup. If the dependency only groups and validates input fields, use a [parameter model](parameter-models.md).

## Dependencies with `yield` and `scope`

```python
from typing import Annotated

from fastapi import Depends
from sqlmodel import Session

from my_app.db import engine


def get_db():
    with Session(engine) as db:
        yield db


DBDep = Annotated[Session, Depends(get_db)]
```

* The default `scope="request"` cleans up after the response is sent. Keep it when a streaming response reads from the resource.
* Use `scope="function"` to release the resource after the path operation returns and before sending the response.
* With `scope="lifespan"`, FastAPI calls the dependency once per worker at startup and cleans up at shutdown. Its inputs must also be lifespan dependencies.

To call `with get_db() as db:` directly as well, decorate `get_db` with `@contextlib.contextmanager` and keep `Depends(get_db)`. Use `@contextlib.asynccontextmanager` for the equivalent `async with` case. FastAPI enters the context manager and injects its yielded value.

## Limit dependency concurrency

Use `max_concurrency` when concurrent dependency calls could exhaust a shared resource, such as a database connection pool.

* Put the limit on the dependency that manages the resource. Its sub-dependencies run before its limit is applied.
* Choose a positive integer from the resource's configured capacity, allowing for other code that uses it. FastAPI doesn't detect the pool size. The default `None` adds no limit.
* Declare one `Annotated` alias and reuse it in the routes that should share the limit. A new `Depends()` object creates a separate limit, even for the same dependency function.

For the `get_db()` dependency above, five available sessions could be shared with this limit.

```python
DBDep = Annotated[Session, Depends(get_db, max_concurrency=5)]
```

Extra calls wait without occupying worker threads. For a dependency with `yield`, FastAPI holds the slot until cleanup finishes, at the time determined by `scope`. Without `yield`, the slot is released when the dependency function finishes.

Each worker process applies its own limit. Account for this when several workers share an external resource.

Before limiting repeated or nested resource dependencies, check whether a request could hold a slot while waiting for another. See [dependencies that need more than one resource](https://fastapi.tiangolo.com/advanced/advanced-dependencies/#dependencies-that-need-more-than-one-resource) for these cases.

## Class dependencies

When an endpoint needs a class instance, prefer an explicit function that constructs it. The function can receive its own dependencies.

```python
from my_app.repositories import ItemRepository


def get_repository(db: DBDep) -> ItemRepository:
    return ItemRepository(db)


RepositoryDep = Annotated[ItemRepository, Depends(get_repository)]
```
