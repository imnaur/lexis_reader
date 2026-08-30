from datetime import datetime
from pydantic import BaseModel, Field


class ReadingProgressCreate(BaseModel):
    book_id: int
    status: str = 'want_to_read'

class ReadingProgressUpdate(BaseModel):
    progress_percentage: float = Field(..., ge=0.0, le=100.0)


class ReadingProgressResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    progress_percentage: float
    update_at: datetime

    class Config:
        from_attributes = True