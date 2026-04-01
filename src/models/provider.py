"""
Model provider abstraction layer.
Switch between Anthropic, Kimi K2.5, and Ollama via .env — zero code changes.
"""

import os
from typing import List, Dict


def get_provider():
    provider = os.getenv("MODEL_PROVIDER", "ollama").lower()
    if provider == "anthropic":
        return AnthropicProvider()
    elif provider in ("kimi", "moonshot"):
        return KimiProvider()
    elif provider == "ollama":
        return OllamaProvider()
    else:
        raise ValueError(f"Unknown provider: {provider}. Choose: anthropic, kimi, ollama")


class AnthropicProvider:
    """Claude models via Anthropic API."""

    def __init__(self):
        import anthropic
        self.client = anthropic.AsyncAnthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )
        self.model = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-20250514")
        self.max_tokens = int(os.getenv("MAX_TOKENS", "1024"))
        print(f"[OpenClaw] Provider: Anthropic ({self.model})")

    async def chat(self, system: str, messages: List[Dict]) -> str:
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=system,
            messages=messages,
        )
        return response.content[0].text


class KimiProvider:
    """Kimi K2.5 via Moonshot AI API (OpenAI-compatible)."""

    def __init__(self):
        from openai import AsyncOpenAI
        self.client = AsyncOpenAI(
            api_key=os.getenv("MOONSHOT_API_KEY"),
            base_url="https://api.moonshot.cn/v1",
        )
        self.model = os.getenv("KIMI_MODEL", "moonshot-v1-8k")
        self.max_tokens = int(os.getenv("MAX_TOKENS", "1024"))
        print(f"[OpenClaw] Provider: Kimi K2.5 / Moonshot ({self.model})")

    async def chat(self, system: str, messages: List[Dict]) -> str:
        all_messages = [{"role": "system", "content": system}] + messages
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=all_messages,
            max_tokens=self.max_tokens,
        )
        return response.choices[0].message.content


class OllamaProvider:
    """Local Ollama models — no API key needed."""

    def __init__(self):
        import aiohttp
        self.session = None
        self.base_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama3")
        self.max_tokens = int(os.getenv("MAX_TOKENS", "1024"))
        print(f"[OpenClaw] Provider: Ollama ({self.model} @ {self.base_url})")

    async def chat(self, system: str, messages: List[Dict]) -> str:
        import aiohttp

        all_messages = [{"role": "system", "content": system}] + messages

        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": all_messages,
                    "stream": False,
                    "options": {"num_predict": self.max_tokens},
                },
                timeout=aiohttp.ClientTimeout(total=60),
            ) as resp:
                data = await resp.json()
                return data["message"]["content"]
