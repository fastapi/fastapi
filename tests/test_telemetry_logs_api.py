from fastapi import FastAPI
from fastapi.telemetry._api import _logs, _unconfigured
from fastapi.testclient import TestClient


def _app() -> FastAPI:
    app = FastAPI()

    @app.get("/")
    def root() -> dict[str, str]:
        return {"ok": "yes"}

    return app


def test_default_logger_provider_is_unconfigured():
    assert _unconfigured(_logs.get_logger_provider())


def test_unconfigured_app_serves_with_opentelemetry_logs_api():
    with TestClient(_app()) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"ok": "yes"}


def test_explicit_logger_provider_uses_provider_get_logger():
    class _Logger:
        def emit(self, *args: object, **kwargs: object) -> None:
            return None

    class _Provider:
        def get_logger(
            self,
            name: str,
            version: str | None = None,
            schema_url: str | None = None,
            attributes: object = None,
            **kwargs: object,
        ) -> _Logger:
            self.seen = (name, version, schema_url)
            return _Logger()

    provider = _Provider()
    app = FastAPI(telemetry={"logger_provider": provider})

    @app.get("/")
    def root() -> dict[str, str]:
        return {"ok": "yes"}

    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert provider.seen[0] == "fastapi"
    assert provider.seen[2] is not None
