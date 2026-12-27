from typing import Annotated

from fastapi import Depends, FastAPI
from fastmcp.dependencies import Depends as MCPDepends

app = FastAPI()
mcp = app.mcp("/assistant")


def get_inventory() -> dict[str, int]:
    return {"plumbus": 5, "portal-gun": 2}


Inventory = Annotated[
    dict[str, int],
    Depends(get_inventory),
    MCPDepends(get_inventory),
]


@mcp.tool
@app.get("/items/{item}/stock")
def get_stock(item: str, stock: Inventory) -> int:
    """Get the number of units of an item in stock."""
    return stock.get(item, 0)
