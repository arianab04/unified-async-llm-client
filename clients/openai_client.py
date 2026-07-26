from typing import AsyncGenerator

from openai import AsyncOpenAI

from clients.base import BaseLLMClient
from schemas import ChatMessage, ModelConfig, ModelResponse


class OpenAIClient(BaseLLMClient):
    def __init__(self, api_key: str):
        self.client = AsyncOpenAI(api_key=api_key)
#asincronia
    async def generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ) -> ModelResponse:

        response = await self.client.chat.completions.create(
            model=config.model,
            messages=[message.model_dump() for message in messages],
            temperature=config.temperature,
            max_tokens=config.max_tokens,
        )

        return ModelResponse(
            content=response.choices[0].message.content or "",
            provider="OpenAI",
            model=config.model,
        )

    async def stream_generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ) -> AsyncGenerator[str, None]:
#streaming
        stream = await self.client.chat.completions.create(
            model=config.model,
            messages=[message.model_dump() for message in messages],
            temperature=config.temperature,
            max_tokens=config.max_tokens,
            stream=True,
        )

        async for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content