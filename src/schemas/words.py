from datetime import datetime
from pydantic import BaseModel, Field


class UserWordCreate(BaseModel):
    word: str = Field(..., max_length=110)
    translation: str = Field(..., max_length=255)
    context: str | None = None  # (the sentence in which the word appears)


class UserWordResponse(UserWordCreate):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class UserWordUpdate(BaseModel):
    word: str | None = None
    translation: str | None = None
    context: str | None = None
