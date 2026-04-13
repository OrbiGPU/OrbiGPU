# OrbiGPU SDK

Official Python SDK for [OrbiGPU](https://orbigpu.com) — a unified API gateway for 100+ LLM models from 15+ providers (OpenAI, Anthropic, DeepSeek, Gemini, Groq, GLM, ...) with automatic failover and smart routing.

[![PyPI version](https://img.shields.io/pypi/v/orbigpu.svg)](https://pypi.org/project/orbigpu/)
[![Python](https://img.shields.io/pypi/pyversions/orbigpu.svg)](https://pypi.org/project/orbigpu/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Why OrbiGPU

- 🚀 **One API, 100+ models** — Pay for what you use, no monthly commitment
- 💰 **$10 free credits** on signup, no credit card required
- 🔁 **Auto failover** — If one provider is down, we route to the next
- 🌐 **Global access** — Works in China, US, EU, anywhere
- 🔌 **OpenAI-compatible** — Drop-in replacement, just change `base_url`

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

## Supported Models

All OpenAI-compatible models via a single API, including:

| Provider | Models | Tier |
|---|---|---|
| OpenAI | `gpt-4o`, `gpt-4o-mini`, `o3-mini` | Premium |
| Anthropic | `claude-opus-4-1`, `claude-sonnet-4-5` | Premium |
| DeepSeek | `deepseek-chat`, `deepseek-reasoner` | Budget |
| Google | `gemini-2.5-pro`, `gemini-2.0-flash` | Free |
| Groq | `llama-3.3-70b`, `mixtral-8x7b` | Free |
| Zhipu | `glm-4.7-flash` | Free |

Full list at [orbigpu.com/models](https://orbigpu.com/models).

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

## Drop-in for OpenAI SDK

If you already have OpenAI SDK code, you only need to change the base URL:

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-your-orbigpu-api-key",
    base_url="https://api.orbigpu.com/v1",  # ← only this line
)
```

## Get Your API Key

1. Sign up at [orbigpu.com](https://orbigpu.com) (no credit card)
2. Dashboard → API Keys → create
3. $10 free credits on signup — enough for ~100,000 tokens on free-tier models

## Examples

- [hello.py](examples/hello.py) — Basic chat completion
- [streaming.py](examples/streaming.py) — Streaming response
- [multi-model.py](examples/multi-model.py) — Compare responses across providers

## License

MIT © OrbiGPU
