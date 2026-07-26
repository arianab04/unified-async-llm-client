from typing import AsyncGenerator

from anthropic import AsyncAnthropic

from clients.base import BaseLLMClient
from schemas import ChatMessage, ModelConfig, ModelResponse


class AnthropicClient(BaseLLMClient):
    def __init__(self, api_key: str):
        self.client = AsyncAnthropic(api_key=api_key)

    async def generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ) -> ModelResponse:

        system = None
        anthropic_messages = []

        for message in messages:
            if message.role == "system":
                system = message.content
            else:
                anthropic_messages.append(
                    {
                        "role": message.role,
                        "content": message.content,
                    }
                )

        response = await self.client.messages.create(
            model=config.model,
            system=system,
            messages=anthropic_messages,
            temperature=config.temperature,
            max_tokens=config.max_tokens,
        )

        return ModelResponse(
            content=response.content[0].text,
            provider="Anthropic",
            model=config.model,
        )

    async def stream_generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ) -> AsyncGenerator[str, None]:

        system = None
        anthropic_messages = []

        for message in messages:
            if message.role == "system":
                system = message.content
            else:
                anthropic_messages.append(
                    {
                        "role": message.role,
                        "content": message.content,
                    }
                )

        async with self.client.messages.stream(
            model=config.model,
            system=system,
            messages=anthropic_messages,
            temperature=config.temperature,
            max_tokens=config.max_tokens,
        ) as stream:

            async for text in stream.text_stream:
                yield text