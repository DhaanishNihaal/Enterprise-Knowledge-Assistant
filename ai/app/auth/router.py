from fastapi import APIRouter, Depends
from app.auth.schemas import RegisterRequest, LoginRequest, UserResponse, TokenResponse
from app.auth.service import register_user, login_user
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponse)
async def register(request: RegisterRequest):
    return await register_user(request)

@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest):
    return await login_user(request)

@router.get("/me", response_model=UserResponse)
async def me(current_user: User = Depends(get_current_user)):
    return UserResponse(
        id=str(current_user.id),
        username=current_user.username,
        email=current_user.email,
        created_at=current_user.created_at,
        updated_at=current_user.updated_at
    )
