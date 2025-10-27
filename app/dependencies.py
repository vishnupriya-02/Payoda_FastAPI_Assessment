# app/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from app.core.security import verify_token
from app.core.logging import log_error

security = HTTPBearer()

def get_current_username(
    token: str = Depends(security),
):
    """
    Dependency to get current authenticated username from JWT token.
    """
    username = verify_token(token.credentials)
    if username is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return username