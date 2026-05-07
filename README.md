# AI Student Performance Backend

Flask backend for authentication, academic records, feedback sentiment, chatbot responses, reports, and scheduled weekly report triggers.

## Setup

Use Python 3.12 for the pinned ML and AI dependencies.

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` with your MongoDB, JWT, Gemini, mail, and n8n settings.

## Run

```powershell
.\.venv312\Scripts\python.exe run.py
```

Health check:

```text
GET http://localhost:5000/api/health
```

Set `SCHEDULER_ENABLED=False` in `.env` if you do not want the weekly background job during local development.
