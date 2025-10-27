# app/schemas/logger.py
from enum import Enum
from pydantic import BaseModel
from typing import Optional

# Based on the 'logger' table image
class LoggerStatus(str, Enum):
    active = "active"     # CHANGED
    inactive = "inactive" # CHANGED

class LoggerOperationType(str, Enum):
    opportunity = "opportunity"
    search = "search"

class LoggerCreateRequest(BaseModel):
    """
    Schema for the POST request body.
    """
    operation_type: LoggerOperationType
    description: str
    status: LoggerStatus