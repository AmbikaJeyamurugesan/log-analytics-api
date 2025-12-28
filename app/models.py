from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base

class LogEvent(Base):
    __tablename__ = "log_events"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, index=True)
    level = Column(String(20), index=True)
    message = Column(String(500))
