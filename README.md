# IA_Engineering_JoaquinBares

Cliente asíncrono unificado para LLMs, con soporte para múltiples proveedores bajo una interfaz común (`BaseLLMClient`). Implementado con Gemini, con arquitectura preparada para sumar más proveedores a través de `AsyncLLMManager`.

## Estructura del proyecto

- `schemas.py` — Modelos de Pydantic: `ChatMessage`, `ModelResponse`, `ModelConfig` (validación de temperature 0-2 y max_tokens).
- `Clients/base.py` — Clase base abstracta `BaseLLMClient` con los métodos `generate()` y `stream()`.
- `Clients/gemini_client.py` — Implementación del cliente para Gemini.
- `Clients/manager.py` — `AsyncLLMManager`, que instancia el proveedor correcto según la variable de entorno `PROVIDER`.
- `config.py` — Carga de variables de entorno (`.env`).
- `main.py` — Script de prueba: llama al modelo en modo normal y en modo streaming.

## Instalación

1. Cloná el repositorio:

2. Creá un entorno virtual con Python 3.12:

3. Instalá las dependencias:

## Variables de entorno

Copiá `.env.example` a un archivo `.env` y completá tu API key:

Podés conseguir una API key de Gemini en [Google AI Studio](https://aistudio.google.com/apikey).

## Cómo correr el script de prueba

Esto va a:
1. Enviar una pregunta corta al modelo en modo normal y mostrar la respuesta completa.
2. Enviar la misma pregunta en modo streaming, mostrando los tokens a medida que llegan.

## Manejo de errores

Los métodos `generate()` y `stream()` capturan cualquier excepción que ocurra durante la llamada a la API (por ejemplo, problemas de red o límites de uso) y devuelven un mensaje de error controlado en lugar de interrumpir la ejecución del programa.