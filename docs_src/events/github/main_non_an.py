from fastapi import Depends, FastAPI
from fastapi.responses import PlainTextResponse
from httpx2 import AsyncClient

app = FastAPI()


def github_api_url() -> str:
    return "https://api.github.com"


async def github_client(base_url: str = Depends(github_api_url, scope="lifespan")):
    async with AsyncClient(base_url=base_url) as client:
        yield client


async def get_latest_release(
    github: AsyncClient = Depends(github_client, scope="lifespan"),
) -> dict:
    response = await github.get("/repos/fastapi/fastapi/releases/latest")
    response.raise_for_status()
    return response.json()


@app.get("/version")
async def read_version(release: dict = Depends(get_latest_release)):
    return {"version": release["tag_name"]}


@app.get("/release-notes", response_class=PlainTextResponse)
async def read_release_notes(release: dict = Depends(get_latest_release)):
    return release["body"] or ""
