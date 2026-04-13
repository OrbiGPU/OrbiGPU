# OrbiGPU

Official Python SDK for [OrbiGPU](https://orbigpu.com) — a unified API gateway for 100+ LLM models from 15+ providers (OpenAI, Anthropic, DeepSeek, Gemini, Groq, GLM, ...) with automatic failover and smart routing.

## Install

```bash
pip install orbigpu
```

## Quickstart

```python
from orbigpu import OrbiGPU

client = OrbiGPU(api_key="sk-your-api-key-from-orbigpu-dot-com")

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "Hello in 3 words"}],
)
print(response.choices[0].message.content)
```

## Drop-in for OpenAI SDK

If you already have OpenAI SDK code, you only need to change the base URL:

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-your-orbigpu-api-key",
    base_url="https://api.orbigpu.com/v1",  # only this line
)
```

## Streaming

```python
stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Write a haiku about APIs"}],
    stream=True,
)
for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

## Get Your API Key

1. Sign up at [orbigpu.com](https://orbigpu.com) (no credit card)
2. Dashboard → API Keys → create
3. $10 free credits on signup — enough for ~100,000 tokens on free-tier models

## Documentation

Full docs + examples: [github.com/OrbiGPU/OrbiGPU](https://github.com/OrbiGPU/OrbiGPU)

## License

MIT © OrbiGPU
