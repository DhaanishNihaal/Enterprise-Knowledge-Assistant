from app.database.mongodb import get_database
from app.models.user import User
from app.auth.schemas import RegisterRequest, LoginRequest, UserResponse, TokenResponse
from app.core.security import hash_password, verify_password, create_access_token
from fastapi import HTTPException, status
from bson import ObjectId

async def register_user(request: RegisterRequest) -> UserResponse:
    db = get_database()
    users_collection = db["users"]

    if await users_collection.find_one({"email": request.email}):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    if await users_collection.find_one({"username": request.username}):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already taken")

    user_dict = request.model_dump()
    user_dict["hashed_password"] = hash_password(user_dict.pop("password"))
    
    new_user = User(**user_dict)
    user_data = new_user.model_dump(by_alias=True, exclude={"id"})
    
    result = await users_collection.insert_one(user_data)
    created_user = await users_collection.find_one({"_id": result.inserted_id})
    
    return UserResponse(
        id=str(created_user["_id"]),
        username=created_user["username"],
        email=created_user["email"],
        created_at=created_user["created_at"],
        updated_at=created_user["updated_at"]
    )

async def login_user(request: LoginRequest) -> TokenResponse:
    db = get_database()
    users_collection = db["users"]

    user = await users_collection.find_one({"email": request.email})
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    if not verify_password(request.password, user["hashed_password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token(user_id=str(user["_id"]))
    return TokenResponse(access_token=access_token)
