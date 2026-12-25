from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import APIKeyHeader

app = FastAPI()

api_key_scheme = APIKeyHeader(name="X-API-Key", auto_error=False)

# This is only a simplified example. Use a real API key store in production.
USERS = {"secret-api-key": "alice"}


def get_current_user(
    api_key: Annotated[str | None, Depends(api_key_scheme)],
) -> str:
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API key",
            headers={"WWW-Authenticate": "APIKey"},
        )
    user = USERS.get(api_key)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "APIKey"},
        )
    return user


CurrentUser = Annotated[str, Depends(get_current_user)]


@app.get("/users/me")
def read_current_user(current_user: CurrentUser):
    return {"username": current_user}
