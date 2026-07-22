from config import PROVIDER
from Clients.gemini_client import GeminiClient
from Clients.base import BaseLLMClient


class AsyncLLMManager:
    def __init__(self, provider: str = None):
        provider = provider or PROVIDER
        self.client: BaseLLMClient = self._load_client(provider)

    def _load_client(self, provider: str) -> BaseLLMClient:
        if provider == "gemini":
            return GeminiClient()
        raise ValueError(f"Proveedor no soportado: {provider}")

    async def generate(self, messages):
        return await self.client.generate(messages)

    async def stream(self, messages):
        async for token in self.client.stream(messages):
            yield token