# Lumisend

See what you send. A simple GUI to run network commands (starting with curl) and get a readable summary of what was sent and what came back, made for non-devs.

> Status: early development (backend first).

## Stack

- Backend: Python, FastAPI
- Frontend: Angular (coming soon)

## Run the backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs

## Structure

```
backend/    FastAPI app
frontend/   Angular app (soon)
```