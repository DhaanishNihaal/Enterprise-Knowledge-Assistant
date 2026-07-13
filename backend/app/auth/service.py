from app.models.user import User
from app.auth.schemas import RegisterRequest, UserResponse, TokenResponse
from app.core.security import hash_password, verify_password, create_access_token
from app.repositories.user_repository import UserRepository
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
import uuid

async def register_user(request: RegisterRequest, session: AsyncSession) -> UserResponse:
    repo = UserRepository(session)

    if await repo.get_by_email(request.email):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    if await repo.get_by_username(request.username):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already taken")

    new_user = User(
        username=request.username,
        email=request.email,
        hashed_password=hash_password(request.password)
    )
    
    created_user = await repo.create_user(new_user)
    await session.commit()
    
    return UserResponse.model_validate(created_user)

async def login_user(username_or_email: str, password: str, session: AsyncSession) -> TokenResponse:
    repo = UserRepository(session)

    user = await repo.get_by_username_or_email(username_or_email)
    
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    if not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token(user_id=str(user.id))
    return TokenResponse(access_token=access_token)
