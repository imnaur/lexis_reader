from coverage.config import process_regexlist
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models.progress import ReadingProgress


async def create_get_progress(db: AsyncSession, user_id: int, book_id: int,
                              status: str = 'want_to_read') -> ReadingProgress:
    result = await db.execute(
        select(ReadingProgress).where(
            ReadingProgress.user_id == user_id,
            ReadingProgress.book_id == book_id
        )
    )
    progress = result.scalars().first()
    if progress:
        return progress
    progress = ReadingProgress(
        user_id=user_id,
        book_id=book_id,
        progress_percentage=0.0,
        status=status
    )
    db.add(progress)
    await db.commit()
    await db.refresh(progress)
    return progress


async def get_user_progress_by_book(db: AsyncSession, user_id: int, book_id: int) -> ReadingProgress | None:
    result = await db.execute(
        select(ReadingProgress).where(
            ReadingProgress.user_id == user_id,
            ReadingProgress.book_id == book_id
        )
    )
    return result.scalars().first()


async def get_all_user_progress(
        db: AsyncSession, user_id: int, status: str | None = None
) -> list[ReadingProgress]:
    query = select(ReadingProgress).where(ReadingProgress.user_id == user_id)
    if status:
        query = query.where(ReadingProgress.status == status)

    result = await db.execute(query)
    return list(result.scalars().all())


from datetime import datetime, timezone


async def update_progress_percentage(
        db: AsyncSession, progress: ReadingProgress, new_percentage: float
) -> ReadingProgress:
    percentage = max(0.0, min(100.0, new_percentage))

    progress.progress_percentage = percentage

    if percentage >= 100.0:
        progress.status = "finished"
    elif percentage > 0.0 and progress.status == "want_to_read":
        progress.status = "reading"

    progress.updated_at = datetime.now(timezone.utc)

    await db.commit()
    await db.refresh(progress)
    return progress


async def delete_progress(db: AsyncSession, progress: ReadingProgress) -> None:
    await db.delete(progress)
    await db.commit()
