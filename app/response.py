# app/response.py
# from app.logger import Logger # REMOVED - Incorrect and unused
from fastapi.responses import JSONResponse # ADDED
import logging # ADDED

logger = logging.getLogger("app") # ADDED

def success_response(message: str, 
    data,
    status_code: int = 200):
    """
    Generates a standardized success response.
    """
    try:
        logger.info(f"Success response: {message}")
        return JSONResponse(
            content={
                "status": "success",
                "message": message,
                "data": data
            },
            status_code=status_code
        )
    except Exception as e:
        logger.error(f"Error generating success response: {e}") # CHANGED
        return JSONResponse(
            content={
                "status": "error",
                "message": "Error generating success response", # CHANGED
                "data": str(e)
            },
            status_code=500
        )


def error_response(
    message: str,
    data: str,
    status_code: int = 400
) -> JSONResponse:
    """
    Generates a standardized error response.
    """

    try:
        logger.error(f"Error response: {message}")
        return JSONResponse(
            content={
                "status": "error",
                "message": message,
                "data": data
            },
            status_code=status_code
        )
    except Exception as e:
        logger.error(f"Error generating error response: {e}") # CHANGED
        return JSONResponse(
            content={
                "status": "error",
                "message": "Error generating error response" # CHANGED
            },
            status_code=500
        )
