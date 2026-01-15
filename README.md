# Task API (FastAPI Proof)

FastAPI + SQLAlchemy + SQLite の最小CRUD API。CIでpytestが回る構成。

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
