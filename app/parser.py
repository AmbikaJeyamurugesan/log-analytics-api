from datetime import datetime
from typing import List
from app.models import LogEvent

def parse_log_line(line: str) -> LogEvent:
    parts = line.strip().split(" ", 3)
    
    timestamp_str = f"{parts[0]} {parts[1]}"
    level = parts[2]
    message = parts[3]
    
    return {
        "timestamp": datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S"),
        "level": level,
        "message": message
    }
    
def parse_log_file(file_path: str) -> List[LogEvent]:
    events = []
    
    with open(file_path, "r") as file:
        for line in file:
            events.append(parse_log_line(line))
    return events
        