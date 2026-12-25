from fastapi import APIRouter, Depends, FastAPI
from fastapi.security import APIKeyHeader
from fastapi.testclient import TestClient

api_key = APIKeyHeader(name="X-Callback-Key")

callback_router = APIRouter()


@callback_router.post("{$callback_url}/done")
def job_done(job_id: int, key: str = Depends(api_key)):
    pass  # pragma: no cover


app = FastAPI()


@app.post("/jobs", callbacks=callback_router.routes)
def create_job():
    return {"ok": True}


client = TestClient(app)


def test_create_job():
    response = client.post("/jobs")
    assert response.status_code == 200, response.text
    assert response.json() == {"ok": True}


def test_openapi_includes_callback_components():
    response = client.get("/openapi.json")
    assert response.status_code == 200, response.text
    components = response.json()["components"]
    assert components["securitySchemes"] == {
        "APIKeyHeader": {"type": "apiKey", "in": "header", "name": "X-Callback-Key"}
    }
    assert set(components["schemas"]) == {"HTTPValidationError", "ValidationError"}
