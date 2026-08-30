from datetime import datetime, timezone

from sqlalchemy import ForeignKey, DateTime, String, UniqueConstraint, Float
from src.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column


class ReadingProgress(Base):
    __tablename__ = 'reading_progress'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), index=True)
    book_id: Mapped[int] = mapped_column(ForeignKey('books.id', ondelete='CASCADE'), index=True)
    progress_percentage: Mapped[float] = mapped_column(Float, default=0.0)  # At what percentage or page did it stop
    status: Mapped[str] = mapped_column(String(50), default="want_to_read")  # want_to_read, reading, finished
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc)
    )  # When was the last time I opened this book
    __table_args__ = (
        UniqueConstraint('user_id', 'book_id', name='uq_user_book_progress'),
    )  # unique -> a single user can't have two progress entries for the same book
