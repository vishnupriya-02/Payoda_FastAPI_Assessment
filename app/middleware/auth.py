# app/middleware/auth.py
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from ..core.security import verify_token
from ..core.logging import log_error

# ADDED: Define paths that should skip authentication
PUBLIC_PATHS = [
    "/auth",
    "/docs",
    "/openapi.json",
    "/favicon.ico",
    "/"
]

class JWTMiddleware(BaseHTTPMiddleware):
    """
    JWT Authentication Middleware.
    Verifies token for protected routes.
    Note: For finer control, use dependencies instead of global middleware.
    This example applies to all routes except /auth.
    """
    def __init__(self, app):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        # CHANGED: Check if the path is one of the public paths
        if any(request.url.path.startswith(path) for path in PUBLIC_PATHS):
            response = await call_next(request)
            return response
        
        authorization = request.headers.get("Authorization")
        if not authorization or not authorization.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Not authenticated")
        
        token = authorization.split(" ")[1]
        username = verify_token(token)
        if not username:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        request.state.user = username
        try:
            response = await call_next(request)
        except Exception as exc:
            log_error(request, exc)
            raise
        return response