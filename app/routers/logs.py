from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.parser import parse_log_line
from app.crud import create_log

router = APIRouter(prefix="/logs", tags=["Logs"])

@router.post("/ingest")
def ingest_logs(lines: list[str], db: Session = Depends(get_db)):
    inserted = 0

    for line in lines:
        parsed = parse_log_line(line)
        if parsed:
            create_log(db, parsed)
            inserted += 1

    return {"inserted": inserted}
