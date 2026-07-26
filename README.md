# Unified Async LLM Client

Cliente asíncrono unificado para OpenAI y Anthropic desarrollado en Python.

## Requisitos

- Python 3.12 o superior
- API Key de OpenAI o Anthropic

## Instalación

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activarlo en Windows:

```bash
.venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Variables de entorno

Crear un archivo `.env` utilizando `.env.example`.

Ejemplo:

```env
PROVIDER=openai
OPENAI_API_KEY=tu_api_key
ANTHROPIC_API_KEY=tu_api_key
```

## Ejecución

```bash
python main.py
```

El programa realiza una consulta al modelo seleccionado y muestra:

- Respuesta completa.
- Respuesta en streaming.