import sqlite3
from collections.abc import Iterator
from dataclasses import dataclass

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI()


@dataclass
class Settings:
    database: str = ":memory:"


def get_settings() -> Settings:
    return Settings()


def get_connection(
    settings: Settings = Depends(get_settings, scope="lifespan"),
) -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(settings.database, check_same_thread=False)
    try:
        connection.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT)")
        connection.execute("INSERT INTO items VALUES (1, 'Coffee'), (2, 'Tea')")
        connection.commit()
        yield connection
    finally:
        connection.close()


def get_item(
    item_id: int,
    connection: sqlite3.Connection = Depends(get_connection, scope="lifespan"),
) -> str:
    row = connection.execute(
        "SELECT name FROM items WHERE id = ?", (item_id,)
    ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return row[0]


@app.get("/items/{item_id}")
def read_item(item: str = Depends(get_item)):
    return {"name": item}
