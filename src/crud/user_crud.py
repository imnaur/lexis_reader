import os

import jwt
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.user import User
from src.schemas.user import UserCreate
from src.core.security import hash_password, verify_password
from datetime import datetime, timedelta, timezone

SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    hashed_password = hash_password(user_in.password)
    db_user = User(
        first_name=user_in.first_name,
        last_name=user_in.last_name,
        email=user_in.email,
        password=hashed_password,
        day_of_birth=user_in.day_of_birth,
        phone_number=user_in.phone_number
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user


def create_access_token(data: dict) -> str:
    """Creates a JWT token based on the provided data """
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp': expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def update_profile(db: AsyncSession, user: User, update_data: dict) -> User:
    """Update profile from current user"""
    for key, value in update_data.items():
        if hasattr(user, key):
            setattr(user, key, value)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def delete_user(db: AsyncSession, user: User) -> None:
    """Delete a user account"""
    await db.delete(user)
    await db.commit()


async def change_user_password(db: AsyncSession, user: User, new_password: str) -> User:
    """Updates the old password to a new one and hashing it"""
    user.password = hash_password(new_password)
    db.add()
    await db.commit()
    await db.refresh(user)
    return user