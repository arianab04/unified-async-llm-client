#Estamos definiendo una clase abstracta (ABC = Abstract Base Class).
#Eso obliga a que cualquier cliente (OpenAI o Anthropic) implemente estos dos métodos:
#generate() → devuelve la respuesta completa.
#stream_generate() → devuelve la respuesta por partes (streaming).


from abc import ABC, abstractmethod
from typing import AsyncGenerator

from schemas import ChatMessage, ModelConfig, ModelResponse


class BaseLLMClient(ABC):
    @abstractmethod
    async def generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ) -> ModelResponse:
        """
        Genera una respuesta completa.
        """
        raise NotImplementedError

    @abstractmethod
    async def stream_generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig,
    ) -> AsyncGenerator[str, None]:
        """
        Genera la respuesta en streaming.
        """
        raise NotImplementedError