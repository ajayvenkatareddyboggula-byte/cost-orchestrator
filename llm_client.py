import os, random
from dataclasses import dataclass

@dataclass
class LLMResult:
    text: str
    input_tokens: int
    output_tokens: int

def call_llm(model: str, prompt: str) -> LLMResult:
    mode = os.getenv("LLM_MODE", "mock")

    if mode == "mock":
        in_tokens = max(1, len(prompt) // 4)
        out_tokens = random.randint(200, 1500)
        return LLMResult(f"[MOCK {model}] done", in_tokens, out_tokens)

    raise ValueError(f"Unknown LLM_MODE: {mode}")