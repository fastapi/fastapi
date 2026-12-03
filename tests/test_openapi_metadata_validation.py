import pytest
from fastapi import FastAPI


def test_empty_title_raises_value_error() -> None:
    with pytest.raises(
        ValueError, match="A title must be provided for OpenAPI, e.g.: 'My API'"
    ):
        FastAPI(title="")


def test_empty_version_raises_value_error() -> None:
    with pytest.raises(
        ValueError, match="A version must be provided for OpenAPI, e.g.: '2.1.0'"
    ):
        FastAPI(version="")


def test_empty_title_and_version_allowed_when_openapi_disabled() -> None:
    app = FastAPI(title="", version="", openapi_url=None)
    assert app.openapi_url is None
