from typing import List

from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_db
from src.schemas.book import BookResponse
from src.crud.book_crud import get_all_books, get_book_by_id, delete_user_book

router = APIRouter(prefix="/books", tags=["Books"])


@router.get("/", response_model=List[BookResponse])
async def get_my_books(db: AsyncSession = Depends(get_db)):
    books = await get_all_books(db=db)
    return books


@router.delete('/{book_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int, db: AsyncSession = Depends(get_db)):
    book = await get_book_by_id(db=db, book_id=book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    await delete_user_book(db=db, db_book=book)
    return None
