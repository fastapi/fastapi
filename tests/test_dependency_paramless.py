from typing import Annotated

import pytest
from fastapi import (
    APIRouter,
    Depends,
    FastAPI,
    HTTPException,
    Query,
    Security,
    WebSocket,
)
from fastapi.security import (
    OAuth2PasswordBearer,
    SecurityScopes,
)
from fastapi.testclient import TestClient
from typing_extensions import TypeAliasType

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def process_auth(
    credentials: Annotated[str | None, Security(oauth2_scheme)],
    security_scopes: SecurityScopes,
):
    # This is an incorrect way of using it, this is not checking if the scopes are
    # provided by the token, only if the endpoint is requesting them, but the test
    # here is just to check if FastAPI is indeed registering and passing the scopes
    # correctly when using Security with parameterless dependencies.
    if "a" not in security_scopes.scopes or "b" not in security_scopes.scopes:
        raise HTTPException(detail="a or b not in scopes", status_code=401)
    return {"token": credentials, "scopes": security_scopes.scopes}


@app.get("/get-credentials")
def get_credentials(
    credentials: Annotated[dict, Security(process_auth, scopes=["a", "b"])],
):
    return credentials


@app.get(
    "/parameterless-with-scopes",
    dependencies=[Security(process_auth, scopes=["a", "b"])],
)
@app.get(
    "/annotated-with-scopes",
    dependencies=[Annotated[dict, Security(process_auth, scopes=["a", "b"])]],
)
def get_parameterless_with_scopes():
    return {"status": "ok"}


@app.get(
    "/parameterless-without-scopes",
    dependencies=[Security(process_auth)],
)
def get_parameterless_without_scopes():
    return {"status": "ok"}


client = TestClient(app)


def test_get_credentials():
    response = client.get("/get-credentials", headers={"authorization": "Bearer token"})
    assert response.status_code == 200, response.text
    assert response.json() == {"token": "token", "scopes": ["a", "b"]}


@pytest.mark.parametrize(
    "path", ["/parameterless-with-scopes", "/annotated-with-scopes"]
)
def test_parameterless_with_scopes(path: str):
    response = client.get(path, headers={"authorization": "Bearer token"})
    assert response.status_code == 200, response.text
    assert response.json() == {"status": "ok"}
    assert app.openapi()["paths"][path]["get"]["security"] == [
        {"OAuth2PasswordBearer": ["a", "b"]}
    ]


def test_parameterless_without_scopes():
    response = client.get(
        "/parameterless-without-scopes", headers={"authorization": "Bearer token"}
    )
    assert response.status_code == 401, response.text
    assert response.json() == {"detail": "a or b not in scopes"}


def test_call_get_parameterless_without_scopes_for_coverage():
    assert get_parameterless_without_scopes() == {"status": "ok"}


def test_annotated_dependencies_on_app_router_and_routes():
    calls = []

    class Check:
        def __init__(self, value: int):
            calls.append(value)

    Checked = Annotated[Check, Depends()]
    Recheck = Annotated[Check, Depends(use_cache=False)]
    RecheckAlias = TypeAliasType("RecheckAlias", Recheck)

    def included():
        calls.append("include")

    def on_router():
        calls.append("router")

    app = FastAPI(dependencies=[Checked])
    router = APIRouter(dependencies=[Annotated[None, Depends(on_router)]])

    @router.get("/", dependencies=[Depends(Check), Recheck])
    def read(check: Checked):
        return "ok"

    @router.websocket("/ws", dependencies=[Annotated[RecheckAlias, "metadata"]])
    async def websocket(ws: WebSocket):
        await ws.accept()
        await ws.send_json("ok")
        await ws.close()

    Included = TypeAliasType("Included", Annotated[None, Depends(included)])
    app.include_router(router, dependencies=[Included])

    with TestClient(app) as client:
        assert client.get("/").status_code == 422
        calls.clear()
        assert client.get("/?value=1").json() == "ok"
        assert calls == [1, "include", "router", 1]
        calls.clear()
        with client.websocket_connect("/ws?value=2") as ws:
            assert ws.receive_json() == "ok"
        assert calls == [2, "include", "router", 2]


@pytest.mark.parametrize(
    "invalid", [str, Annotated[str, "metadata"], Annotated[str, Depends(), Query()]]
)
def test_invalid_parameterless_annotation(invalid):
    app = FastAPI()
    with pytest.raises(TypeError, match="Depends"):
        app.get("/", dependencies=[invalid])(lambda: None)
