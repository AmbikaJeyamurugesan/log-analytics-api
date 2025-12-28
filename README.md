# Log Analytics Backend (FastAPI)

A Log Analytics Backend API built using FastAPI, SQLAlchemy, and MySQL.
The system ingests application logs, stores them efficiently, and exposes analytics APIs for filtering, aggregation, and monitoring.

## 🚀 Features
* Log ingestion via REST API
* Log parsing and validation
* Filter logs by level & date range

## Analytics:
* Logs count by severity
* Top frequent messages
* Logs per day
* Pagination support
* Tested using PyTest
* Scalable database design with SQLAlchemy ORM

## 🛠 Tech Stack

* **Backend:** Python, FastAPI
* **Database:** MySQL (MariaDB compatible)
* **ORM:** SQLAlchemy
* **Testing:** PyTest, FastAPI TestClient
* **Server:** Uvicorn

## 📦 Installation
```
git clone https://github.com/your-username/log-analytics-backend.git
cd log-analytics-backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## ⚙️ Database Setup

Create database in MySQL:

`CREATE DATABASE log_analytics;`

Update database URL in app/database.py.

**Create tables:**

`python -c "from app.database import Base, engine; from app import models; Base.metadata.create_all(bind=engine)"`

## ▶️ Run Server
`uvicorn app.main:app --reload`


**API Docs available at:**
http://127.0.0.1:8000/docs

## 🧪 Run Tests
`pytest -v`