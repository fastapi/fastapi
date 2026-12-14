import warnings; warnings.filterwarnings("ignore")
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel
import starlette, pydantic

print("starlette", starlette.__version__, "| pydantic", pydantic.VERSION)

class Item(BaseModel):
    x: int

app = FastAPI()

@app.post("/items")
def create(item: Item): return item

c = TestClient(app, raise_server_exceptions=False)
H = {"content-type": "application/json"}
for label, body in [("NaN", b'{"x": NaN}'),
                    ("Infinity", b'{"x": Infinity}'),
                    ("1e999", b'{"x": 1e999}'),
                    ("surrogate", b'{"x": "\\ud800"}')]:
    r = c.post("/items", content=body, headers=H)
    print(f"{label:10s} -> {r.status_code}  {r.text[:90]}")
