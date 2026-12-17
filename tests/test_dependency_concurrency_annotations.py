from __future__ import annotations

import gc
import inspect
from dataclasses import dataclass
from functools import partial, update_wrapper, wraps
from typing import Annotated
from weakref import ref

import pytest
from fastapi import Depends, FastAPI
from fastapi.dependencies.models import (
    _is_async_gen_callable_cached,
    _is_coroutine_callable_cached,
    _is_gen_callable_cached,
)
from fastapi.dependencies.utils import get_dependant
from fastapi.testclient import TestClient


def get_session(): ...


def get_repo(s: Annotated[str, Depends(get_session, max_concurrency=1)]): ...


session = Depends(get_session, max_concurrency=1)
SessionDep = Annotated[str, session]


class Repo:
    def __init__(self, s: Annotated[str, Depends(get_session, max_concurrency=1)]): ...

    def __call__(self, s: Annotated[str, Depends(get_session, max_concurrency=1)]): ...


class OtherRepo(Repo):
    pass


@dataclass
class Wrapper:
    __signature__: inspect.Signature

    def __call__(self, **kwargs): ...


def get_limit(call):
    (dependency,) = get_dependant(path="/", call=call).dependencies
    assert dependency.concurrency is not None
    return dependency.concurrency


def test_repeated_inspection_shares_the_inline_limit():
    @wraps(partial(get_repo))
    def wrapped(): ...

    assert get_limit(get_repo) is get_limit(get_repo)
    assert get_limit(wrapped) is get_limit(get_repo)
    assert get_limit(Repo) is get_limit(OtherRepo)
    assert get_limit(Repo("a")) is get_limit(Repo("b").__call__)
    assert get_limit(Repo) is not get_limit(Repo("a"))


def test_identical_inline_limits_are_independent():
    def endpoint(
        *,
        a: Annotated[str, Depends(get_session, max_concurrency=1)],
        b: Annotated[str, Depends(get_session, max_concurrency=1)],
    ): ...

    a, b = get_dependant(path="/", call=endpoint).dependencies
    assert a.concurrency is not b.concurrency


@pytest.mark.anyio
async def test_alias_shares_its_limit_with_an_evaluated_signature():
    def endpoint(s: SessionDep): ...

    wrapper = Wrapper(inspect.signature(endpoint, eval_str=True))
    limit = get_limit(wrapper)
    assert limit is session._concurrency
    assert get_limit(endpoint).get_semaphore() is limit.get_semaphore()


def test_wrappers_with_their_own_postponed_annotations():
    def other_repo(s: Annotated[str, Depends(get_session, max_concurrency=1)]): ...

    first = Wrapper(inspect.signature(get_repo))
    second = Wrapper(inspect.signature(other_repo))
    update_wrapper(first, get_repo)
    update_wrapper(second, get_repo)
    assert get_limit(first) is get_limit(first)
    assert get_limit(first) is not get_limit(second)


def test_limit_does_not_keep_app_alive():
    def create_app():
        app = FastAPI()

        @app.get("/")
        def endpoint(s: SessionDep):
            return app.title

        return app

    app = create_app()
    app_ref = ref(app)
    assert TestClient(app).get("/").json() == app.title
    del app
    # Simulate eviction from the bounded callable classification caches.
    _is_gen_callable_cached.cache_clear()
    _is_async_gen_callable_cached.cache_clear()
    _is_coroutine_callable_cached.cache_clear()
    gc.collect()
    assert app_ref() is None
