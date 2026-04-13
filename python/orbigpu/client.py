"""OrbiGPU client — thin wrapper around the official `openai` SDK.

Because OrbiGPU is OpenAI-compatible, the SDK reuses `openai.OpenAI` /
`openai.AsyncOpenAI` and only overrides `base_url` and default headers.
This gives us streaming, retries, async, tool-calling, vision, etc. for
free — anything the upstream openai-python package supports.
"""

from __future__ import annotations

import os
from typing import Any

try:
    from openai import AsyncOpenAI, OpenAI
except ImportError as exc:
    raise ImportError(
        "orbigpu requires the `openai` package. Install it with `pip install openai`."
    ) from exc


DEFAULT_BASE_URL = "https://api.orbigpu.com/v1"
DEFAULT_TIMEOUT = 60.0
_USER_AGENT = "orbigpu-python/0.1.0"


def _resolve_api_key(api_key: str | None) -> str:
    key = api_key or os.environ.get("ORBIGPU_API_KEY") or os.environ.get("OPENAI_API_KEY")
    if not key:
        raise ValueError(
            "OrbiGPU API key not provided. Pass `api_key=...` or set ORBIGPU_API_KEY env var. "
            "Get your free key at https://orbigpu.com (no credit card required)."
        )
    return key


def _resolve_base_url(base_url: str | None) -> str:
    return base_url or os.environ.get("ORBIGPU_BASE_URL") or DEFAULT_BASE_URL


def OrbiGPU(
    api_key: str | None = None,
    base_url: str | None = None,
    timeout: float | None = DEFAULT_TIMEOUT,
    **kwargs: Any,
) -> OpenAI:
    """Create a synchronous OrbiGPU client (alias for `openai.OpenAI`).

    Args:
        api_key: OrbiGPU API key. If not provided, reads `ORBIGPU_API_KEY`
            or `OPENAI_API_KEY` environment variable.
        base_url: API base URL. Defaults to `https://api.orbigpu.com/v1`.
        timeout: Request timeout in seconds (default 60).
        **kwargs: Additional arguments forwarded to `openai.OpenAI`.

    Returns:
        An `openai.OpenAI` client configured for OrbiGPU.
    """
    return OpenAI(
        api_key=_resolve_api_key(api_key),
        base_url=_resolve_base_url(base_url),
        timeout=timeout,
        default_headers={"User-Agent": _USER_AGENT, **kwargs.pop("default_headers", {})},
        **kwargs,
    )


def AsyncOrbiGPU(
    api_key: str | None = None,
    base_url: str | None = None,
    timeout: float | None = DEFAULT_TIMEOUT,
    **kwargs: Any,
) -> AsyncOpenAI:
    """Create an asynchronous OrbiGPU client (alias for `openai.AsyncOpenAI`).

    Same arguments as `OrbiGPU()`, but returns an async client.
    """
    return AsyncOpenAI(
        api_key=_resolve_api_key(api_key),
        base_url=_resolve_base_url(base_url),
        timeout=timeout,
        default_headers={"User-Agent": _USER_AGENT, **kwargs.pop("default_headers", {})},
        **kwargs,
    )
