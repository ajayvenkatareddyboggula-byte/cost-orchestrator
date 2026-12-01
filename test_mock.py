from dotenv import load_dotenv
load_dotenv()

from orchestrator.llm_client import call_llm
from orchestrator.pricing import calculate_cost

m = "claude-haiku-5-5"
r = call_llm(m, "Say hello in Telugu")
print(r.text)
print("Tokens:", r.input_tokens, r.output_tokens)
print(f"Cost: ${calculate_cost(m, r.input_tokens, r.output_tokens):.6f}")
