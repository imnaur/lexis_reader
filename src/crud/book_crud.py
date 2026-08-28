from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models import Book
from src.schemas.book import BookCreate


async def create_book(db: AsyncSession, book_in: BookCreate) -> Book:
    db_book = Book(
        title=book_in.title,
        author=book_in.author,
        original_language=book_in.original_language,
        year_of_publication=book_in.year_of_publication
    )
    db.add(db_book)
    await db.commit()
    await db.refresh(db_book)
    return db_book


async def get_all_books(db: AsyncSession) -> list[Book]:
    query = select(Book)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_book_by_id(db: AsyncSession, book_id: int) -> Book | None:
    query = select(Book).where(Book.id == book_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()


async def delete_user_book(db: AsyncSession, db_book: Book) -> None:
    await db.delete(db_book)
    await db.commit()
