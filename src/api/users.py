from fastapi import APIRouter, HTTPException

from src.api.dependencies import SessionDep
from src.schemas.users import UserCreateSchema, UserResponseSchema, UserLoginSchema, UserTokenSchema
from src.exceptions import UsernameTakenError, UserNotFoundError
from src.services.users import UserService
from src.repositories.users import UserRepository

users_router = APIRouter(tags=["Users"])

@users_router.get("/current_user")
async def get_current_user(session: SessionDep):
    ...
    return {"message": "Current user information"}

@users_router.post("/users", response_model=UserResponseSchema, status_code=201)
async def create_user(user: UserCreateSchema, session: SessionDep):
    try:
        return await UserService(UserRepository(session)).create_user(user)
    except UsernameTakenError:
        raise HTTPException(status_code=409, detail="Логин уже занят")

@users_router.post("/login", response_model=UserTokenSchema)
async def login(user: UserLoginSchema, session: SessionDep):
    try:
        return await UserService(UserRepository(session)).get_user_token(user.username, user.password)
    except UserNotFoundError as e:
        raise HTTPException(status_code=401, detail=str(e))