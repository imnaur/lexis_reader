from typing import List

from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_db
from src.schemas.favorite_books import FavoriteBooksCreate, FavoriteBooksResponse
from src.crud.favorite_books import create_fav_book, get_user_fav_books, delete_fav_book

router = APIRouter(prefix="/books", tags=["Books"])


@router.post("/", response_model=FavoriteBooksResponse)
async def add_book_to_favorites(
        book_in: FavoriteBooksCreate,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return await create_fav_book(db=db, book_in=book_in, user_id=current_user.id)
