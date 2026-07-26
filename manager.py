import os

from clients.anthropic_client import AnthropicClient
from clients.openai_client import OpenAIClient
from schemas import ChatMessage, ModelConfig, ModelResponse


class AsyncLLMManager:
    def __init__(self, provider: str):
        provider = provider.lower()

        if provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY no encontrada.")
            self.client = OpenAIClient(api_key)

        elif provider == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY no encontrada.")
            self.client = AnthropicClient(api_key)

        else:
            raise ValueError(f"Proveedor '{provider}' no soportado.")

    async def generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ) -> ModelResponse:
        return await self.client.generate(messages, config)

    async def stream_generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ):
        async for token in self.client.stream_generate(messages, config):
            yield token