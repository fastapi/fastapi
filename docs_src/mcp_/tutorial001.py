from fastapi import FastAPI

app = FastAPI()
mcp = app.mcp()

stock = {"plumbus": 5, "portal-gun": 2}


@mcp.tool
def get_stock(item: str) -> int:
    """Get the number of units of an item in stock."""
    return stock.get(item, 0)
