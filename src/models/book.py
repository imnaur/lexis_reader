from sqlalchemy import String, Text, Integer, ForeignKey
from src.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column

class Book(Base):
    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'),index=True)
    title: Mapped[str] = mapped_column(String(255), index=True)
    author: Mapped[str] = mapped_column(String(100), index=True)
    original_language: Mapped[str] = mapped_column(String(55), default='English')
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    year_of_publication: Mapped[int | None] = mapped_column(Integer, nullable=True)
    file_path: Mapped[str] = mapped_column(String(500))
    genre: Mapped[str | None] = mapped_column(String(100), nullable=True)