# Path Operations and Routing

## Including routers

Declare prefixes, tags, and dependencies shared by every inclusion on the router. Pass an option to `include_router()` when it belongs to that particular inclusion, such as a second URL prefix for the same router.

```python
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI
from my_app.auth import User, verify_user

CurrentUserDep = Annotated[User, Depends(verify_user)]
router = APIRouter(prefix="/items", tags=["items"], dependencies=[CurrentUserDep])


@router.get("/")
def list_items() -> list[str]:
    return []


app = FastAPI()
app.include_router(router)
```

## Use one HTTP operation per function

Give `@router.get("/items")` and `@router.post("/items")` separate handlers so each can declare its own inputs and return type. Factor shared logic into a function or dependency.
