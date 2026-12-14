# Pydantic

## Required fields and parameters

Leave required parameters and model fields without a default. Use `Field(gt=0)` to constrain a required field. Add `= None` only when omission is allowed.

```python
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float = Field(gt=0)


@app.post("/items/")
async def create_item(item: Item, project_id: Annotated[int, Query()]) -> Item:
    return item
```

## Constrained root values

For a body that is a list or another single value, declare the type directly. FastAPI creates a Pydantic `TypeAdapter` for it, so a `RootModel` wrapper is unnecessary.

```python
from fastapi import Body

ItemIDs = Annotated[list[int], Field(min_length=1)]


@app.post("/item-ids/")
async def create_items(items: Annotated[ItemIDs, Body()]) -> list[int]:
    return items
```
