from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import LogEvent
from app import models
from datetime import date

def create_log(db: Session, log_data: dict):
    log = LogEvent(**log_data)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log

def count_logs_by_level(db: Session) -> dict:
    query = (db.query(models.LogEvent.level, func.count(models.LogEvent.id)).group_by(models.LogEvent.level).all())

    if not query:
        return None
    return {level: count for level, count in query}

def count_top_messages(db: Session, limit: int) -> dict:
    query = (db.query(models.LogEvent.message, func.count(models.LogEvent.id)).group_by(models.LogEvent.message).order_by(func.count(models.LogEvent.id).desc()).limit(limit=limit).all())
    
    return {message: count for message, count in query}

def filter_level_date(db: Session, level: str, start: date, end: date) -> dict:
    query = (db.query(models.LogEvent).filter(models.LogEvent.level == level).filter(models.LogEvent.timestamp >= start).filter(models.LogEvent.timestamp <= end).order_by(models.LogEvent.timestamp.desc()).all())
    
    return [ {"id": log.id, "timestamp": log.timestamp, "level": log.level, "message": log.message} for log in query ]

def logs_per_day(db: Session, level: str) -> dict:
    results = (
        db.query(
            func.date(models.LogEvent.timestamp).label("day"),
            func.count(models.LogEvent.id).label("count")
        )
        .group_by(func.date(models.LogEvent.timestamp))
        .order_by(func.date(models.LogEvent.timestamp))
        .all()
    )

    return [{"day": day, "count": count} for day, count in results]