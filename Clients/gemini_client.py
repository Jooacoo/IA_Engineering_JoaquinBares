from google import genai
from schemas import ChatMessage, ModelResponse, ModelConfig
from config import GEMINI_API_KEY
from Clients.base import BaseLLMClient

class GeminiClient(BaseLLMClient):
    def __init__(self, config: ModelConfig = None):
        self.config = config or ModelConfig()
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    async def generate(self, messages: list[ChatMessage]) -> ModelResponse:
        try:
            prompt = "\n".join(
                f"{message.role}: {message.content}"
                for message in messages
            )
            response = await self.client.aio.models.generate_content(
                model=self.config.model,
                contents=prompt,
                config=genai.types.GenerateContentConfig(
                    temperature=self.config.temperature,
                    max_output_tokens=self.config.max_tokens,
                ),
            )
            return ModelResponse(text=response.text)
        except Exception as e:
            return ModelResponse(text=f"Error: {e}")

    async def stream(self, messages: list[ChatMessage]):
        try:
            prompt = "\n".join(
                f"{message.role}: {message.content}"
                for message in messages
            )
            stream = await self.client.aio.models.generate_content_stream(
                model=self.config.model,
                contents=prompt,
                config=genai.types.GenerateContentConfig(
                    temperature=self.config.temperature,
                    max_output_tokens=self.config.max_tokens,
                ),
            )
            async for chunk in stream:
                if chunk.text:
                    yield chunk.text
        except Exception as e:
            yield f"Error: {e}"
                   
