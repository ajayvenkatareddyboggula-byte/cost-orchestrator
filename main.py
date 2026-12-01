import os
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from orchestrator.jobs import start_job, get_job, list_jobs
from orchestrator.budget import _conn, spent_today, spent_this_month

app = FastAPI(title="Cost-Aware Orchestrator")

def check_key(x_api_key):
    expected = os.getenv("API_KEY")
    if not expected or x_api_key != expected:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

class TaskIn(BaseModel):
    task: str
    files_touched: int = 1

@app.get("/")
def dashboard():
    return FileResponse("static/index.html")

@app.get("/health")
def health():
    return {"status": "ok", "llm_mode": os.getenv("LLM_MODE"), "approval_mode": os.getenv("APPROVAL_MODE")}

@app.post("/tasks")
def create_task(body: TaskIn, x_api_key: str = Header(default=None)):
    check_key(x_api_key)
    job_id = start_job(body.task, body.files_touched)
    return {"job_id": job_id, "status": "running"}

@app.get("/tasks")
def tasks(x_api_key: str = Header(default=None)):
    check_key(x_api_key)
    return {"jobs": list_jobs()}

@app.get("/tasks/{job_id}")
def task_status(job_id: str, x_api_key: str = Header(default=None)):
    check_key(x_api_key)
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@app.get("/spend")
def spend(x_api_key: str = Header(default=None)):
    check_key(x_api_key)
    with _conn() as c:
        rows = c.execute(
            "SELECT ts, task, model, cost FROM spend ORDER BY id DESC LIMIT 20"
        ).fetchall()
    return {
        "today": round(spent_today(), 6),
        "this_month": round(spent_this_month(), 6),
        "daily_limit": float(os.getenv("DAILY_BUDGET_USD", "5.00")),
        "monthly_limit": float(os.getenv("MONTHLY_BUDGET_USD", "50.00")),
        "recent": [{"ts": r[0], "task": r[1], "model": r[2], "cost": round(r[3], 6)} for r in rows],
    }
