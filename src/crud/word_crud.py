from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models import UserWord
from src.schemas.words import UserWordCreate


async def create_user_word(db: AsyncSession, word_in: UserWordCreate, user_id: int) -> UserWord:
    db_word = UserWord(
        user_id=user_id,
        word=word_in.word,
        translation=word_in.translation,
        context=word_in.context
    )
    db.add(db_word)
    await db.commit()
    await db.refresh(db_word)
    return db_word


async def get_user_words(db: AsyncSession, user_id: int) -> list[UserWord]:
    query = select(UserWord).where(UserWord.user_id == user_id)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_one_user_word_by_id(db: AsyncSession, word_id: int, user_id: int) -> UserWord | None:
    query = select(UserWord).where(UserWord.id == word_id, UserWord.user_id == user_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()


async def delete_user_word(db: AsyncSession, db_word: UserWord) -> None:
    await db.delete(db_word)
    await db.commit()


async def update_user_word(db: AsyncSession, db_word: UserWord, update_data: dict) -> UserWord:
    for key, value in update_data.items():
        setattr(db_word, key, value)
    await db.commit()
    await db.refresh(db_word)
    return db_word
