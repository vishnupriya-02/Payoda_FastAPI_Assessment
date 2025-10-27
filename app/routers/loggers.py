# app/routers/loggers.py
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

# Import this module's controller and schema
from app.controllers import controller
from app.schemas import logger as schema_logger
from app.models.database import get_db
from app.core.logging import logger
from app.response import success_response, error_response

# ADDED: Import your security dependency
from app.dependencies import get_current_username 

# 1. Initialize the router
router = APIRouter()

@router.post("/log", 
    dependencies=[Depends(get_current_username)] 
)
async def create_log(
    log_request: schema_logger.LoggerCreateRequest, # Use the schema for the request body
    request: Request,
    db: Session = Depends(get_db),
):
    """
    API endpoint to create a new log entry.
    This is the "execution part" that calls the controller.
    """
    try:
        logger.info(f"Router: Received request to create new log entry")
        
        # 2. Call the controller to perform database actions
        new_log_entry = controller.create_log_entry(db, log_request)

        # 3. Format the data for the success response
        
        # 4. Return a standard success response
        return success_response(
            message="Log entry created successfully", 
            data= new_log_entry, 
            status_code=201 # 201 Created
        )

    except HTTPException as http_exc:
        # Handle known exceptions (e.g., validation errors)
        logger.error(f"Router: HTTPException while creating log: {http_exc.detail}", exc_info=True)
        return error_response(
            message="Error creating log entry",
            data=str(http_exc.detail),
            status_code=http_exc.status_code
        )
    except Exception as e:
        # Handle all other unknown/database errors
        logger.error(f"Router: Unhandled error creating log entry: {str(e)}", exc_info=True)
        return error_response(
            message="Error creating log entry",
            data=str(e),
            status_code=500
        )

@router.get("/log", 
    dependencies=[Depends(get_current_username)]
)
async def get_log(
    log_id: int, # This is the query parameter ?log_id=...
    request: Request,
    db: Session = Depends(get_db),
):
    """
    API endpoint to retrieve a single log entry by its ID.
    """
    try:
        logger.info(f"Router: Received request to get log entry with id {log_id}")
        
        # 1. Call the controller to perform database actions
        log_entry = controller.get_log_entry_by_id(db, log_id)

        # 2. Handle the "not found" case
        if not log_entry:
            logger.warning(f"Router: Log entry {log_id} not found, returning 404")
            return error_response(
                message="Log entry not found",
                data=f"No log with id {log_id}",
                status_code=404
            )
        
        # 3. Format the data for the success response
        log_data = log_entry
        
        logger.info(f"Router: Successfully found log {log_id}, returning data.")
        # 4. Return a standard success response
        return success_response(
            message="Log entry retrieved successfully",
            data=log_data,
            status_code=200
        )

    except Exception as e:
        # Handle all other unknown/database errors
        logger.error(f"Router: Unhandled error getting log entry: {str(e)}", exc_info=True)
        return error_response(
            message="Error retrieving log entry",
            data=str(e),
            status_code=500
        )
