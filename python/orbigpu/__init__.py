"""OrbiGPU Python SDK — unified API gateway for 100+ LLM models.

Quickstart:
    from orbigpu import OrbiGPU

    client = OrbiGPU(api_key="sk-...")
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": "Hello"}],
    )
    print(response.choices[0].message.content)

OrbiGPU is OpenAI-compatible, so if you already have OpenAI SDK code,
you only need to change the `base_url`:

    from openai import OpenAI
    client = OpenAI(api_key="sk-orbigpu-...", base_url="https://api.orbigpu.com/v1")
"""

from .client import OrbiGPU, AsyncOrbiGPU

__version__ = "0.1.0"
__all__ = ["OrbiGPU", "AsyncOrbiGPU", "__version__"]
