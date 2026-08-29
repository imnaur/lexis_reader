from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models.favorite_books import FavoriteBooks
from src.schemas.favorite_books import FavoriteBooksCreate


async def create_fav_book(db: AsyncSession, book_in: FavoriteBooksCreate, user_id: int) -> FavoriteBooks:
    db_book = FavoriteBooks(
        user_id=user_id,
        book_id=book_in.book_id,
        status=book_in.status
    )
    db.add(db_book)
    await db.commit()
    await db.refresh(db_book)
    return db_book


async def get_user_fav_books(db: AsyncSession, user_id: int) -> list[FavoriteBooks]:
    query = select(FavoriteBooks).where(FavoriteBooks.user_id == user_id)
    result = await db.execute(query)
    return list(result.scalars().all())


async def delete_fav_book(db: AsyncSession, db_book: FavoriteBooks) -> None:
    await db.delete(db_book)
    await db.commit()
