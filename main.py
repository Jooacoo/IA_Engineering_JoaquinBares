import asyncio
from Clients.gemini_client import GeminiClient
from schemas import ChatMessage

async def main():
    client = GeminiClient()
    messages = [
        ChatMessage(role="user", content="Hola, ¿cómo estás?")
    ]
    print("===Respuesta===")
    response = await client.generate(messages)
    print(response.text)
    print("\n===Streaming===")
    async for token in client.stream(messages):
        print(token, end="", flush=True)
    print()

if __name__ == "__main__":
    asyncio.run(main())