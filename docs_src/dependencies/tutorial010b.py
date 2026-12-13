from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI
from httpx2 import AsyncClient

app = FastAPI()


@asynccontextmanager
async def github_client():
    async with AsyncClient(base_url="https://api.github.com") as client:
        yield client


GitHubClient = Annotated[AsyncClient, Depends(github_client, scope="lifespan")]


@app.get("/release")
async def read_release(github: GitHubClient):
    response = await github.get("/repos/fastapi/fastapi/releases/latest")
    response.raise_for_status()
    return response.json()["tag_name"]
