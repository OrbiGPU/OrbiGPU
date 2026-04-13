"""Unit tests for orbigpu.client — offline, no network, no real API key required."""

import os
import pytest
from orbigpu import OrbiGPU, AsyncOrbiGPU, __version__


def test_version_exposed():
    assert __version__ == "0.1.0"


def test_client_creation_with_key():
    client = OrbiGPU(api_key="sk-test-fake")
    assert client.api_key == "sk-test-fake"
    assert str(client.base_url).rstrip("/") == "https://api.orbigpu.com/v1"


def test_async_client_creation_with_key():
    client = AsyncOrbiGPU(api_key="sk-test-fake")
    assert client.api_key == "sk-test-fake"


def test_env_var_api_key(monkeypatch):
    monkeypatch.setenv("ORBIGPU_API_KEY", "sk-env-fake")
    client = OrbiGPU()
    assert client.api_key == "sk-env-fake"


def test_fallback_to_openai_api_key(monkeypatch):
    monkeypatch.delenv("ORBIGPU_API_KEY", raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "sk-openai-fake")
    client = OrbiGPU()
    assert client.api_key == "sk-openai-fake"


def test_missing_key_raises(monkeypatch):
    monkeypatch.delenv("ORBIGPU_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="API key not provided"):
        OrbiGPU()


def test_custom_base_url():
    client = OrbiGPU(api_key="sk-x", base_url="https://api-staging.orbigpu.com/v1")
    assert "staging" in str(client.base_url)


def test_env_var_base_url(monkeypatch):
    monkeypatch.setenv("ORBIGPU_BASE_URL", "https://api-staging.orbigpu.com/v1")
    client = OrbiGPU(api_key="sk-x")
    assert "staging" in str(client.base_url)


@pytest.mark.skipif(
    not os.environ.get("ORBIGPU_CI_TEST_API_KEY"),
    reason="ORBIGPU_CI_TEST_API_KEY not set (integration test skipped)",
)
def test_integration_real_api():
    """Runs against real api.orbigpu.com when CI api_key is configured."""
    client = OrbiGPU(api_key=os.environ["ORBIGPU_CI_TEST_API_KEY"])
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": "Say OK"}],
        max_tokens=10,
    )
    assert resp.choices[0].message.content
