# app/models/activity_log.py
from sqlalchemy import Column, Integer, Text, DateTime, Enum as SQLEnum
from sqlalchemy.sql import func
from .database import Base
import enum

class LoggerType(str, enum.Enum):
    opportunity = "opportunity"
    search = "search"

class LoggerStatus(str, enum.Enum):
    active = "active"     # CHANGED
    inactive = "inactive" # CHANGED

class Logger(Base): # CHANGED from ActivityLog
    __tablename__ = "logger"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    option_type = Column(SQLEnum(LoggerType), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(SQLEnum(LoggerStatus), default=LoggerStatus.active)

    def __repr__(self):
        # CHANGED to Logger
        return f"<Logger(id={self.id}, type={self.option_type}, description={self.description[:50]}...)>"