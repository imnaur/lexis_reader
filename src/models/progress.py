import datetime

from sqlalchemy import ForeignKey, DateTime
from src.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column

class ReadingProgress(Base):
    __tablename__ = 'reading_progress'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'),index=True)
    book_id: Mapped[int] = mapped_column(ForeignKey('books.id', ondelete='CASCADE'),index=True)
    progress_percentage: Mapped[float] = mapped_column(default=0.0) #  At what percentage or page did it stop
    updated_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow
    ) # When was the last time I opened this book
