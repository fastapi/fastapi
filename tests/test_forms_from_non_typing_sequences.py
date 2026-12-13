import pytest
from fastapi import FastAPI, File, Form
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/form/python-list")
def post_form_param_list(items: list = Form()):
    return items


@app.post("/form/python-set")
def post_form_param_set(items: set = Form()):
    return items


@app.post("/form/python-tuple")
def post_form_param_tuple(items: tuple = Form()):
    return items


@app.post("/file/python-list")
def post_file_param_list(files: list = File()):
    return [len(file) for file in files]


@app.post("/file/optional-python-list")
def post_optional_file_param_list(files: list | None = File(None)):
    return [len(file) for file in files or []]


client = TestClient(app)


def test_python_list_param_as_form():
    response = client.post(
        "/form/python-list", data={"items": ["first", "second", "third"]}
    )
    assert response.status_code == 200, response.text
    assert response.json() == ["first", "second", "third"]


def test_python_set_param_as_form():
    response = client.post(
        "/form/python-set", data={"items": ["first", "second", "third"]}
    )
    assert response.status_code == 200, response.text
    assert set(response.json()) == {"first", "second", "third"}


def test_python_tuple_param_as_form():
    response = client.post(
        "/form/python-tuple", data={"items": ["first", "second", "third"]}
    )
    assert response.status_code == 200, response.text
    assert response.json() == ["first", "second", "third"]


@pytest.mark.parametrize("path", ["/file/python-list", "/file/optional-python-list"])
def test_python_list_param_as_file(path: str):
    response = client.post(
        path,
        files=[
            ("files", ("a.txt", b"ab", "text/plain")),
            ("files", ("b.txt", b"xyz", "text/plain")),
        ],
    )
    assert response.status_code == 200, response.text
    assert response.json() == [2, 3]
