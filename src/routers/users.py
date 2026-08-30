from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_db
from src.core.security import verify_password
from src.models.user import User
from sqlalchemy import select
from src.schemas.user import LoginSchema, UserCreate, UserResponse, UpdatePassword
from src.crud.user_crud import create_user, create_access_token, update_profile, delete_user, change_user_password

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login")
async def login(credentials: LoginSchema, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == credentials.email))
    user = result.scalars().first()

    if not user or not verify_password(credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный email или пароль"
        )

    access_token = create_access_token(data={"sub": user.email})

    return {"access_token": access_token, "token_type": "bearer"}


@router.post('/create', response_model=UserResponse)
async def login_create(user_in: UserCreate, db: AsyncSession = Depends(get_db)) -> UserResponse:
    new_user = await create_user(db=db, user_in=user_in)
    return new_user


@router.get('/profile')
async def get_current_user(user_in: UserResponse, db: AsyncSession = Depends(get_db)) -> UserResponse:
    current_user = await db.execute(select(User).where(User.id == user_in.id))
    return current_user


@router.patch('/profile/update', response_model=UserResponse)
async def profile_update(
        update_data: dict,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)) -> UserResponse:
    updated_profile = await update_profile(db=db, user=current_user, update_data=update_data)
    return updated_profile


@router.delete('/delete', status_code=status.HTTP_204_NO_CONTENT)
async def delete_current_user(
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)):
    await delete_user(db=db, user=current_user)
    return None


@router.post('/update_password', response_model=UserResponse)
async def update_password(
        password_data: UpdatePassword,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db),
) -> User:
    updated_user = await change_user_password(
        db=db,
        user=current_user,
        new_password=password_data.new_password
    )
    return updated_user
