import asyncio
import re
import sys

import pytest
from fastapi import APIRouter, FastAPI, Request, Response
from pytest_codspeed.plugin import get_plugin as get_codspeed_plugin
from starlette.types import Message

if "--codspeed" not in sys.argv:
    pytest.skip(
        "Benchmark tests are skipped by default; run with --codspeed.",
        allow_module_level=True,
    )

GROUP_COUNT = 30
ROUTES_PER_GROUP = 20
LAYOUTS = [
    "flat",
    "include-prefix",
    "router-prefix",
    "path-prefix",
    "dynamic-prefix",
    "dynamic-router-prefix",
    "dynamic-path-prefix",
    "nested",
    "single-router",
]
FIRST_PATH = "/api/v1/groups/00/items/00/42"
LAST_GROUP_PATH = f"/api/v1/groups/{GROUP_COUNT - 1:02}"
LAST_PATH = f"{LAST_GROUP_PATH}/items/{ROUTES_PER_GROUP - 1:02}/42"
MISSING_PATH = f"{LAST_GROUP_PATH}/items/{ROUTES_PER_GROUP:02}/42"
NOT_FOUND = (404, b'{"detail":"Not Found"}')


async def read_item(request: Request) -> Response:
    return Response(request.path_params["item_id"])


def _add_routes(router: FastAPI | APIRouter, prefix: str = "") -> None:
    for index in range(ROUTES_PER_GROUP):
        router.add_api_route(f"{prefix}/items/{index:02}/{{item_id}}", read_item)


def _create_app(layout: str) -> FastAPI:
    app = FastAPI(openapi_url=None)
    parent = APIRouter()
    base_path = "/api/{version}" if layout.startswith("dynamic-") else "/api/v1"
    for group in range(GROUP_COUNT):
        group_path = f"/groups/{group:02}"
        prefix = base_path + group_path
        if layout == "flat":
            _add_routes(app, prefix)
        elif layout == "single-router":
            _add_routes(parent, prefix)
        elif layout in ("router-prefix", "dynamic-router-prefix"):
            router = APIRouter(prefix=prefix)
            _add_routes(router)
            app.include_router(router)
        elif layout in ("path-prefix", "dynamic-path-prefix"):
            router = APIRouter()
            _add_routes(router, prefix)
            app.include_router(router)
        else:
            router = APIRouter()
            _add_routes(router)
            if layout in ("include-prefix", "dynamic-prefix"):
                app.include_router(router, prefix=prefix)
            elif layout == "nested":
                parent.include_router(router, prefix=group_path)
            else:
                raise ValueError(layout)
    if layout == "nested":
        app.include_router(parent, prefix=base_path)
    elif layout == "single-router":
        app.include_router(parent)
    return app


@pytest.fixture(scope="module", params=LAYOUTS)
def app(request: pytest.FixtureRequest) -> FastAPI:
    return _create_app(request.param)


async def _get(app: FastAPI, path: str) -> tuple[int, bytes]:
    # Dispatch directly through ASGI to keep client overhead out of the measurement.
    messages: list[Message] = []

    async def receive() -> Message:
        return {"type": "http.request", "body": b""}

    async def send(message: Message) -> None:
        messages.append(message)

    await app(
        {
            "type": "http",
            "method": "GET",
            "path": path,
            "headers": [],
            "query_string": b"",
        },
        receive,
        send,
    )
    return messages[0]["status"], messages[1]["body"]


@pytest.mark.benchmark(min_time=3, max_rounds=1)
@pytest.mark.parametrize(
    ("path", "expected"),
    [
        pytest.param(FIRST_PATH, (200, b"42"), id="first-route"),
        pytest.param(LAST_PATH, (200, b"42"), id="last-route"),
        pytest.param("/api/v1/missing", NOT_FOUND, id="404"),
        pytest.param(MISSING_PATH, NOT_FOUND, id="404-in-prefix"),
    ],
)
def test_routing(
    benchmark, app: FastAPI, path: str, expected: tuple[int, bytes]
) -> None:
    with asyncio.Runner() as runner:

        def request() -> tuple[int, bytes]:
            return runner.run(_get(app, path))

        assert request() == expected
        assert benchmark(request) == expected


@pytest.mark.timeout(60)
@pytest.mark.parametrize("layout", LAYOUTS)
def test_first_request(benchmark, layout: str, pytestconfig: pytest.Config) -> None:
    # Only Walltime supports multiple rounds in pedantic mode.
    rounds = 10 if get_codspeed_plugin(pytestconfig).mode == "walltime" else 1

    def setup():
        # Let only this app's route registration warm the regex cache.
        re.purge()
        return (_create_app(layout),), {}

    with asyncio.Runner() as runner:

        def request(app: FastAPI) -> tuple[int, bytes]:
            return runner.run(_get(app, LAST_PATH))

        result = benchmark.pedantic(
            request, setup=setup, rounds=rounds, warmup_rounds=1
        )
        assert result == (200, b"42")
