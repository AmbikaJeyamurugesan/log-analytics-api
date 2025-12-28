from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.analytics import count_by_level, filter_by_time, peak_log_hour
from app.crud import count_logs_by_level, count_top_messages, filter_level_date, logs_per_day
from datetime import date
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request

router = APIRouter(prefix="/analytics", tags=["Analytics"])

templates = Jinja2Templates(directory="app/templates")

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})


@router.get("/levels")
def log_levels(db: Session = Depends(get_db)):
    return count_by_level(db)


@router.get("/time-range")
def logs_by_time(
    start: datetime = Query(...),
    end: datetime = Query(...),
    db: Session = Depends(get_db),
):
    return filter_by_time(db, start, end)

@router.get("/count-by-level")
def count_by_level(db: Session = Depends(get_db)):
    return count_logs_by_level(db)

@router.get("/top-messages")
def top_messages(db: Session = Depends(get_db), limit: int=5):
    return count_top_messages(db, limit)

@router.get("/filter")
def filter_messages(level: str, start: date, end: date, db: Session = Depends(get_db)):
    return filter_level_date(db, level, start, end)

@router.get("/logs-per-day")
def logs_per_day_api(level: str, db: Session = Depends(get_db)):
    return logs_per_day(db, level)

@router.get("/peak-hour")
def peak_hour(db: Session = Depends(get_db)):
    return peak_log_hour(db)