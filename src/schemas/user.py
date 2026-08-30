from pydantic import BaseModel, Field, EmailStr


class UserCreate(BaseModel):
    first_name: str = Field(..., max_length=55)
    last_name: str = Field(..., max_length=55)
    email: EmailStr
    password: str = Field(..., min_length=6)  # Min length from password
    day_of_birth: int | None = None
    phone_number: str | None = Field(None, max_length=20)


class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    day_of_birth: int | None = None
    phone_number: str | None = None

    class Config:
        from_attributes = True


class LoginSchema(BaseModel):
    email: str
    password: str


class UpdatePassword(BaseModel):
    id: int
    email: EmailStr
    password: str = Field(..., min_length=6)
