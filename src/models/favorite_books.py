from sqlalchemy import ForeignKey, String
from src.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column


class FavoriteBooks(Base):
    __tablename__ = 'favorite_books'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), index=True)
    book_id: Mapped[int] = mapped_column(ForeignKey('books.id', ondelete='CASCADE'), index=True)
    status: Mapped[str] = mapped_column(String, default="want_to_read") #example: 'finished', 'reading'