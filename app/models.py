from pydantic import BaseModel, Field
from uuid import UUID, uuid4

class QuoteCreate(BaseModel):
    text: str = Field(..., min_length=1, max_length=500)
    author: str = Field(..., min_length=1, max_length=100)
    tags: list[str] = []

class Quote(QuoteCreate):
    id: UUID = Field(default_factory=uuid4)