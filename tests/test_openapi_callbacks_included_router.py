from typing import Any

import pytest
from fastapi import APIRouter, FastAPI, WebSocket
from fastapi.testclient import TestClient
from inline_snapshot import snapshot
from pydantic import BaseModel


class Event(BaseModel):
    id: int


def make_callback_router(prefix: str = "") -> APIRouter:
    router = APIRouter(prefix=prefix)

    @router.post("{$request.query.callback_url}/events")
    def event_callback(body: Event):  # pragma: no cover
        pass

    return router


def include_in_parent(router: APIRouter, times: int = 1, **kwargs: Any) -> APIRouter:
    for _ in range(times):
        parent = APIRouter()
        parent.include_router(router, **kwargs)
        router = parent
    return router


def get_openapi_for_callbacks(
    callback_router: APIRouter, *, via_include_router: bool = False
) -> dict[str, Any]:
    app = FastAPI()
    if via_include_router:
        api_router = APIRouter()

        @api_router.post("/subscriptions")
        def create_subscription(callback_url: str):  # pragma: no cover
            pass

        app.include_router(api_router, callbacks=callback_router.routes)
    else:

        @app.post("/subscriptions", callbacks=callback_router.routes)
        def create_subscription(callback_url: str):  # pragma: no cover
            pass

    client = TestClient(app)
    response = client.get("/openapi.json")
    assert response.status_code == 200, response.text
    return response.json()


def get_callbacks(openapi: dict[str, Any]) -> dict[str, Any]:
    return openapi["paths"]["/subscriptions"]["post"]["callbacks"]


@pytest.mark.parametrize("times", [1, 2])
def test_callbacks_from_included_router_match_direct_routes(times: int):
    direct = get_openapi_for_callbacks(make_callback_router())
    nested = get_openapi_for_callbacks(
        include_in_parent(make_callback_router(), times=times)
    )
    assert get_callbacks(nested) == get_callbacks(direct)
    assert nested["components"] == direct["components"]


def test_callbacks_from_included_router_passed_to_include_router():
    direct = get_openapi_for_callbacks(make_callback_router(), via_include_router=True)
    nested = get_openapi_for_callbacks(
        include_in_parent(make_callback_router()), via_include_router=True
    )
    assert get_callbacks(nested) == get_callbacks(direct)


def test_callbacks_from_included_router_keep_router_prefix():
    openapi = get_openapi_for_callbacks(
        include_in_parent(make_callback_router(prefix="/v1"))
    )
    assert list(get_callbacks(openapi)["event_callback"]) == [
        "/v1{$request.query.callback_url}/events"
    ]


def test_callbacks_from_included_router_keep_include_prefix():
    openapi = get_openapi_for_callbacks(
        include_in_parent(make_callback_router(), prefix="/hooks")
    )
    assert list(get_callbacks(openapi)["event_callback"]) == [
        "/hooks{$request.query.callback_url}/events"
    ]


def test_non_http_routes_in_included_callback_router_are_skipped():
    callback_router = make_callback_router()

    @callback_router.websocket("/ws")
    async def ws_callback(websocket: WebSocket):  # pragma: no cover
        pass

    openapi = get_openapi_for_callbacks(include_in_parent(callback_router))
    assert list(get_callbacks(openapi)) == ["event_callback"]


def test_callbacks_from_included_router_openapi_schema():
    openapi = get_openapi_for_callbacks(include_in_parent(make_callback_router()))
    assert get_callbacks(openapi) == snapshot(
        {
            "event_callback": {
                "{$request.query.callback_url}/events": {
                    "post": {
                        "summary": "Event Callback",
                        "operationId": "event_callback__request_query_callback_url__events_post",
                        "requestBody": {
                            "content": {
                                "application/json": {
                                    "schema": {"$ref": "#/components/schemas/Event"}
                                }
                            },
                            "required": True,
                        },
                        "responses": {
                            "200": {
                                "description": "Successful Response",
                                "content": {"application/json": {"schema": {}}},
                            },
                            "422": {
                                "description": "Validation Error",
                                "content": {
                                    "application/json": {
                                        "schema": {
                                            "$ref": "#/components/schemas/HTTPValidationError"
                                        }
                                    }
                                },
                            },
                        },
                    }
                }
            }
        }
    )
