# Cost-Aware Multi-Agent Orchestrator

Routes coding tasks to the cheapest suitable Claude model, enforces budgets,
and asks for phone approval (ntfy) before risky or costly steps.

## Features
- Rule-based model router (Haiku / Sonnet / Opus)
- Per-task, daily, monthly budget limits (SQLite)
- Planner -> Coder -> Reviewer pipeline
- Mobile approval via ntfy push notifications
- FastAPI server and web dashboard
- Mock mode (no API cost) for development

## Setup
    python -m venv venv
    venv\Scripts\activate
    pip install fastapi uvicorn pydantic python-dotenv aiosqlite httpx pytest
    copy .env.example .env     (then edit .env)
    uvicorn main:app --reload

Open http://127.0.0.1:8000/

## Tests
    python -m pytest tests -v

## Security notes
- Never commit .env.
- Use a long random NTFY_TOPIC and API_KEY.
- Do not expose the server to the internet without proper auth.
