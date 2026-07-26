import asyncio
import os

from dotenv import load_dotenv
from openai import (
    APIConnectionError,
    AuthenticationError,
    RateLimitError,
)

from manager import AsyncLLMManager
from schemas import ChatMessage, ModelConfig

# Carga las variables de entorno desde el archivo .env
load_dotenv()


async def main():
    provider = os.getenv("PROVIDER", "openai")

    manager = AsyncLLMManager(provider)

    messages = [
        ChatMessage(
            role="user",
            content="¿Qué es la entropía?"
        )
    ]

    config = ModelConfig(
        model="gpt-4.1-mini",
        temperature=0.7,
        max_tokens=300,
    )

    try:
        print("=== Respuesta completa ===\n")

        response = await manager.generate(messages, config)

        print(response.content)

        print("\n=== Streaming ===\n")

        async for token in manager.stream_generate(messages, config):
            print(token, end="", flush=True)

        print()

    except AuthenticationError:
        print("\n❌ Error: API Key inválida.")

    except RateLimitError:
        print("\n❌ Error: Se alcanzó el límite de solicitudes de la API.")

    except APIConnectionError:
        print("\n❌ Error: No se pudo conectar con la API.")

    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")


if __name__ == "__main__":
    asyncio.run(main())