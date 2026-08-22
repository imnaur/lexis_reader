from sqlalchemy import String, Integer
from src.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column


class User(Base):
    __tablename__ = 'users'

    first_name: Mapped[str] = mapped_column(String(55), index=True)
    last_name: Mapped[str] = mapped_column(String(55), index=True)
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    day_of_birth: Mapped[int | None] = mapped_column(Integer, nullable=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    phone_number: Mapped[str | None] = mapped_column(String(20), nullable=True)
    password: Mapped[str] = mapped_column(String(255))
