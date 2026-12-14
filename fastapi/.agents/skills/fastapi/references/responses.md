# Responses

Declare a return type such as `Item`, `list[int]`, or `dict[str, str]`. FastAPI uses it to validate, filter, document, and serialize the result. Pydantic serializes it directly in Rust. The alternative response classes `ORJSONResponse` and `UJSONResponse` are deprecated.

Use `response_model` when the endpoint returns a different type from the public schema. Keep the actual Python return annotation. Here FastAPI filters `secret_key` out of the response.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str


class InternalItem(Item):
    secret_key: str


@app.get("/items/me", response_model=Item)
async def get_item() -> InternalItem:
    return InternalItem(name="Plumbus", secret_key="internal")
```
