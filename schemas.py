from pydantic import BaseModel, Field

class ModelConfig(BaseModel):
    model: str = "gemini-flash-lite-latest"
    temperature: float = Field(default=1.0, ge=0, le=2)
    max_tokens: int = Field(default=1024, gt=0)

class ChatMessage(BaseModel):
    role: str
    content: str

class ModelResponse(BaseModel):
    text: str