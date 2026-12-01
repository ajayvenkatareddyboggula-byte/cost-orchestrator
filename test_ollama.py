from dotenv import load_dotenv
load_dotenv()

from orchestrator.agents import run_pipeline
from orchestrator.budget import spent_today

steps, error = run_pipeline("add a docstring to a function that adds two numbers", 1)
for s in steps:
    print(f"\nDONE {s.agent:<9} {s.model:<18} simulated ${s.cost:.5f}")
    print(s.output[:300])
if error:
    print("STOPPED:", error)
print(f"\nSimulated spend today: ${spent_today():.5f}")
