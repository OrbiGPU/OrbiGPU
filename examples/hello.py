"""OrbiGPU SDK quickstart — basic chat completion.

Run:
    pip install orbigpu
    export ORBIGPU_API_KEY="sk-your-key-from-orbigpu-dot-com"
    python hello.py
"""

from orbigpu import OrbiGPU

client = OrbiGPU()  # reads ORBIGPU_API_KEY env var

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say hello in 3 words."},
    ],
    max_tokens=50,
)

print(response.choices[0].message.content)
print(f"\nTokens used: {response.usage.total_tokens}")
