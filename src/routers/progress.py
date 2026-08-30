from typing import List

from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_db
from src.models import User
from src.models.progress import ReadingProgress
from src.routers.users import get_current_user
from src.schemas.book import BookTarget
from src.schemas.progress import ReadingProgressUpdate, ReadingProgressResponse, ReadingProgressCreate
from src.crud.progress_crud import create_get_progress, get_user_progress_by_book, get_all_user_progress, \
    update_progress_percentage, delete_progress

router = APIRouter(prefix="/progress", tags=["Progress"])


@router.post('/', response_model=ReadingProgressResponse)
async def add_progress(
        progress_in: ReadingProgressCreate,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
) -> ReadingProgressResponse:
    new_progress = await create_get_progress(
        db=db,
        user_id=current_user.id,
        book_id=progress_in.book_id,
        status=progress_in.status
    )
    return new_progress


@router.get('/my_progress', response_model=ReadingProgressResponse)
async def get_users_progress(
        book_id: int,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
) -> ReadingProgress:
    users_progress = await get_user_progress_by_book(
        db=db,
        user_id=current_user.id,
        book_id=book_id
    )
    if not users_progress:
        raise HTTPException(status_code=404, detail="Progress is not found!")

    return users_progress


@router.delete('/delete_progress', status_code=status.HTTP_204_NO_CONTENT)
async def delete_users_progress(
        target: BookTarget,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
) -> None:
    progress_object = await get_user_progress_by_book(
        db=db,
        user_id=current_user.id,
        book_id=target.book_id
    )
    if not progress_object:
        raise HTTPException(status_code=404, detail="Progress is not found!")
    await delete_progress(db=db, progress=progress_object)
    return None


@router.get('/all', response_model=List[ReadingProgressResponse])
async def get_all_progress(
        status: str | None = None,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
) -> list[ReadingProgress]:
    return await get_all_user_progress(db=db, user_id=current_user.id, status=status)


@router.patch('/{book_id}/percentage', response_model=ReadingProgressResponse)
async def update_percentage(
        book_id: int,
        progress_data: ReadingProgressUpdate,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
) -> ReadingProgress:
    progress_object = await get_user_progress_by_book(
        db=db, user_id=current_user.id, book_id=book_id
    )
    if not progress_object:
        raise HTTPException(status_code=404, detail="Progress is not found!")

    updated = await update_progress_percentage(
        db=db, progress=progress_object, new_percentage=progress_data.progress_percentage
    )
    return updated
