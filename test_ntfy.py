import os
from dotenv import load_dotenv
load_dotenv()

os.environ["APPROVAL_MODE"] = "ntfy"
os.environ["APPROVAL_TIMEOUT_S"] = "120"

from orchestrator.agents import run_pipeline

steps, error = run_pipeline("migrate production database", 8)
for s in steps:
    print(f"DONE {s.agent:<9} {s.model:<18} ${s.cost:.4f}")
if error:
    print("STOPPED:", error)
