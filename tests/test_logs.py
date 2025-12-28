from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ingest_logs():
    payload = [
        "2025-01-01 10:00:00 INFO User logged in",
        "2025-01-01 10:05:00 ERROR Database failed"
    ]

    response = client.post("/logs/ingest", json=payload)

    assert response.status_code == 200
    assert response.json()["inserted"] == 2

def test_count_by_level():
    response = client.get("/analytics/count-by-level")

    assert response.status_code == 200
    data = response.json()

    assert "INFO" in data
    assert "ERROR" in data

def test_filter_logs():
    response = client.get(
        "/analytics/filter",
        params={
            "level": "INFO",
            "start": "2025-01-01",
            "end": "2025-01-02"
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)
