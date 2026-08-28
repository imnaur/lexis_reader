from typing import List

from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_db
from src.schemas.words import UserWordCreate, UserWordResponse, UserWordUpdate
from src.crud.word_crud import create_user_word, get_user_words, get_one_user_word_by_id, delete_user_word, \
    update_user_word

router = APIRouter(prefix="/words", tags=["Words"])


@router.post("/", response_model=UserWordResponse)
async def add_word(
        word_data: UserWordCreate,
        db: AsyncSession = Depends(get_db)
):
    user_id = 1  # temporary

    new_word = await create_user_word(db=db, word_in=word_data, user_id=user_id)
    return new_word


@router.get("/", response_model=List[UserWordResponse])
async def get_my_words(db: AsyncSession = Depends(get_db)):
    user_id = 1  # temporary
    words = await get_user_words(db=db, user_id=user_id)
    return words


@router.patch('/{word_id}', status_code=status.HTTP_204_NO_CONTENT)
async def update_word(word_id: int, word_data: UserWordUpdate, db: AsyncSession = Depends(get_db)):
    user_id = 1  # temporary
    word = await get_one_user_word_by_id(db=db, word_id=word_id, user_id=user_id)
    if not word:
        raise HTTPException(status_code=404, detail="Слово не найдено")
    update_data = word_data.dict(exclude_unset=True)
    await update_user_word(db=db, db_word=word, update_data=update_data)
    return None


@router.delete('/{word_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_word(word_id: int, user_id: int, db: AsyncSession = Depends(get_db)):
    user_id = 1  # temporary
    word = await get_one_user_word_by_id(db=db, word_id=word_id, user_id=user_id)
    if not word:
        raise HTTPException(status_code=404, detail="Слово не найдено")
    await delete_user_word(db=db, db_word=word)
    return None
