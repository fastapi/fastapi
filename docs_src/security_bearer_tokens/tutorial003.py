from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

app = FastAPI()

bearer_scheme = HTTPBearer()

# This is only a simplified example. In production, use a secure token
# validation mechanism, such as verifying a JWT signature or looking up
# a hashed token in a database.
USERS = {"secret-token": "alice", "other-token": "bob"}


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer_scheme)],
) -> str:
    user = USERS.get(credentials.credentials)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


CurrentUser = Annotated[str, Depends(get_current_user)]


@app.get("/users/me")
def read_current_user(current_user: CurrentUser):
    return {"username": current_user}


@app.get("/admin")
def read_admin(current_user: CurrentUser):
    if current_user != "alice":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions",
        )
    return {"message": "Welcome, admin"}
