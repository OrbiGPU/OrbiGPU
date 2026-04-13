"""OrbiGPU SDK streaming example — real-time token-by-token output.

Run:
    export ORBIGPU_API_KEY="sk-your-key"
    python streaming.py
"""

from orbigpu import OrbiGPU

client = OrbiGPU()

stream = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Write a haiku about unified AI APIs."},
    ],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)

print()  # final newline
