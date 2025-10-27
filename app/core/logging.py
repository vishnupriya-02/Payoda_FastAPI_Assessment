# app/core/logging.py
import logging
from fastapi import Request
from starlette.responses import JSONResponse

# Configure centralized logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("app")

def log_request(request: Request):
    logger.info(f"Request: {request.method} {request.url.path} - User-Agent: {request.headers.get('user-agent')}")

def log_response(request: Request, response: JSONResponse):
    logger.info(f"Response: {request.method} {request.url.path} - Status: {response.status_code}")

def log_error(request: Request, exc: Exception):
    logger.error(f"Error in {request.method} {request.url.path}: {str(exc)}")