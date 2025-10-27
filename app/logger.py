# app/models/logger.py
from sqlalchemy import Column, Integer, Text, DateTime, Enum as SQLEnum
from sqlalchemy.sql import func
from ..models.database import Base

class LoggerType(str, enum.Enum):
    OPPORTUNITY = "opportunity"
    SEARCH = "search"

class LoggerStatus(str, enum.Enum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"

class Logger(Base):
    _tablename_ = "logger"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    option_type = Column(SQLEnum(LoggerType), nullable=False)
    description = Column(Text, nullable=False)
    status = Column(SQLEnum(LoggerStatus), default=LoggerStatus.ACTIVE)

    def _repr_(self):
        return f"<Logger(id={self.id}, type={self.option_type}, description={self.description[:50]}...)>"