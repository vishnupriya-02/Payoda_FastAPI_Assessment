# app/controllers/controller.py
from sqlalchemy.orm import Session
from datetime import datetime
import logging # ADDED

# Assuming 'Logger' is your model in app/models/activity_log.py
from app.models.activity_log import Logger # ADDED
from app.schemas import logger as schema_logger # CHANGED ALIAS

logger = logging.getLogger("app") # ADDED


def create_log_entry(db: Session, log_data: schema_logger.LoggerCreateRequest): # CHANGED ALIAS
    """
    Creates a new log entry in the database.
    This function ONLY handles database actions.
    """
    logger.info("Controller: Creating new log entry in database")
    
    # 1. Create the SQLAlchemy model instance
    new_log = Logger(
        created_at= datetime.utcnow(), # ADDED THIS LINE BACK
        option_type=log_data.operation_type,
        description=log_data.description,
        status=log_data.status
    )
    

    # 2. Perform database actions (add, commit, refresh)
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    log = [{
        "id": new_log.id,
        "created_at": new_log.created_at.isoformat(),
        "option_type": new_log.option_type,
        "description": new_log.description,
        "status": new_log.status
    }]
    logger.info(f"Controller: Log entry {new_log.id} successfully saved.")
    
    # 3. Return the newly created database object
    return log

def get_log_entry_by_id(db: Session, log_id: int) -> Logger | None:
    """
    Fetches a single log entry from the database by its ID.
    This function ONLY handles database actions.
    """
    logger.info(f"Controller: Fetching log entry with id {log_id}")
    log_entry = db.query(Logger).filter(Logger.id == log_id).first()
    if log_entry:
        logger.info(f"Controller: Found log entry {log_id}")
        log = log = [{
        "id": log_entry.id,
        "created_at": log_entry.created_at.isoformat(),
        "option_type": log_entry.option_type,
        "description": log_entry.description,
        "status": log_entry.status
    }]
    else:
        logger.warning(f"Controller: Log entry {log_id} not found")
            
    return log