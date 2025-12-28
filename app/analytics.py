from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime
from app import models
from app.models import LogEvent


def count_by_level(db: Session):
    return (
        db.query(LogEvent.level, func.count(LogEvent.id))
        .group_by(LogEvent.level)
        .all()
    )


def filter_by_time(
    db: Session,
    start_time: datetime,
    end_time: datetime
):
    return (
        db.query(LogEvent)
        .filter(LogEvent.timestamp >= start_time)
        .filter(LogEvent.timestamp <= end_time)
        .all()
    )

def peak_log_hour(db: Session):
    result = (
        db.query(
            func.hour(models.LogEvent.timestamp).label("hour"),
            func.count(models.LogEvent.id)
        )
        .group_by("hour")
        .order_by(func.count(models.LogEvent.id).desc())
        .first()
    )    
    return {"hours": result[0], "count": result[1]}