from fastapi import FastAPI
from app.parser import parse_log_file
from app.routers import analytics
from app.routers import logs
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request

templates = Jinja2Templates(directory="app/templates")

app = FastAPI()

LOG_FILE = "logs\sample.log"

app.include_router(analytics.router)
app.include_router(logs.router)

@app.get("/logs/load")
def load_logs():
    events = parse_log_file(LOG_FILE)
    
    return {
        "count": len(events),
        "sample": events[:2]
    }
    