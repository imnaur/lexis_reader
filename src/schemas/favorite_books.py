from pydantic import BaseModel


class FavoriteBooksResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    status: str

    class Config:
        from_attributes = True
