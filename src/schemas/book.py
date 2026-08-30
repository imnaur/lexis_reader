from pydantic import BaseModel, Field

#only admin can add a book
class BookBase(BaseModel):
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=110)
    original_language: str | None = None
    year_of_publication: int | None = None
    genre: str | None = None


class BookCreate(BookBase):
    file_path: str


class BookResponse(BookBase):
    id: int
    user_id: int
    file_path: str
    genre: str | None = None

    class Config:
        from_attributes = True
