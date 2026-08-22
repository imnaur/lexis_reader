import datetime
from sqlalchemy import String, Text, DateTime, ForeignKey
from src.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column

class UserWord(Base):
    __tablename__ = 'user_words'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), index=True)
    word: Mapped[str] = mapped_column(String(100), index=True) #English word
    translation: Mapped[str] = mapped_column(String(255)) # translation of this word
    context: Mapped[str | None] = mapped_column(Text, nullable=True) # sentence (optional)

    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow) # or server_default=func.now()
