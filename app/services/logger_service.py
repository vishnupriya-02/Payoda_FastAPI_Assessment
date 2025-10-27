# app/services/logger_service.py
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from ..models.activity_log import Logger
from ..schemas.logger import LoggerCreate, Logger
from ..core.logging import log_error
from typing import Optional, List

def create_logger(db: Session, logger_entry: LoggerCreate) -> Optional[Logger]:
    """
    Create a new logger entry in the database.
    """
    db_logger = Logger(**logger_entry.dict())
    try:
        db.add(db_logger)
        db.commit()
        db.refresh(db_logger)
        return db_logger
    except SQLAlchemyError as e:
        log_error(None, e)  # Request not available in service
        db.rollback()
        return None

def get_loggers(db: Session, skip: int = 0, limit: int = 100) -> List[Logger]:
    """
    Retrieve a list of logger entries from the database.
    """
    return db.query(Logger).offset(skip).limit(limit).all()

def get_logger(db: Session, logger_id: int) -> Optional[Logger]:
    """
    Retrieve a single logger entry by ID.
    """
    return db.query(Logger).filter(Logger.id == logger_id).first()