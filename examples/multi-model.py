"""OrbiGPU SDK multi-model example — compare responses across providers.

Run:
    export ORBIGPU_API_KEY="sk-your-key"
    python multi-model.py
"""

from orbigpu import OrbiGPU

client = OrbiGPU()

MODELS = [
    "gpt-4o-mini",       # OpenAI
    "claude-haiku-4-5",  # Anthropic
    "deepseek-chat",     # DeepSeek (budget)
    "gemini-2.5-flash",  # Google (free tier)
    "glm-4.7-flash",     # Zhipu (free tier)
]

prompt = "In exactly 10 words, describe what a unified LLM API gateway does."

for model in MODELS:
    print(f"\n=== {model} ===")
    try:
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=100,
        )
        print(resp.choices[0].message.content.strip())
    except Exception as e:
        print(f"[error] {type(e).__name__}: {e}")
