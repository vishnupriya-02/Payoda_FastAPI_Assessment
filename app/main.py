# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from redis.asyncio import Redis
from sqlalchemy.exc import SQLAlchemyError
from app.core.logging import log_request, log_response, logger,log_error
from app.core.config import settings
from app.models.database import engine, get_db, Base # CHANGED
# from app.models.activity_log import Base # REMOVED
from app.routers import auth, loggers
from app.middleware.auth import JWTMiddleware
from app.middleware.cors import add_cors
import uvicorn


# Create tables
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    redis = Redis.from_url(settings.REDIS_URL)
    FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
    yield
    # Shutdown
    await redis.close()

app = FastAPI(title="Assessment FastAPI App", description="JWT Auth, Caching, DB API", lifespan=lifespan)

# Add middlewares
add_cors(app)
app.add_middleware(JWTMiddleware)

# Include routers
app.include_router(auth.router)
app.include_router(loggers.router)

@app.middleware("http")
async def log_middleware(request: Request, call_next):
    """
    Centralized logging middleware for requests and responses.
    """
    log_request(request)
    try:
        response = await call_next(request)
        # ADDED: Check if response is loggable to avoid errors
        if isinstance(response, JSONResponse):
            log_response(request, response)
        return response
    except Exception as exc:
        log_error(request, exc)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal Server Error"}
        )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)