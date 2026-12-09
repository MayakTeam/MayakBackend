from fastapi import APIRouter, Depends, HTTPException

from src.api.dependencies import SessionDep, UserLoginDep
from src.authentication import check_authentication
from src.schemas.users import UserCreateSchema, UserResponseSchema, UserLoginSchema, UserTokenSchema
from src.exceptions import UsernameTakenError, UserNotFoundError
from src.services.users import UserService
from src.repositories.users import UserRepository

users_administration_router = APIRouter(tags=["Users Administration"])
users_router = APIRouter(tags=["Users"], dependencies=[Depends(check_authentication)])

@users_administration_router.post("/users", response_model=UserResponseSchema, status_code=201)
async def create_user(user: UserCreateSchema, session: SessionDep):
    try:
        return await UserService(UserRepository(session)).create_user(user)
    except UsernameTakenError:
        raise HTTPException(status_code=409, detail="Логин уже занят")

@users_router.get("/users/current", response_model=UserResponseSchema)
async def get_current_user(data: UserLoginDep, session: SessionDep):
    try:
        user = await UserService(UserRepository(session)).get_user_by_username(data["sub"])
        return user
    except UserNotFoundError:
        raise HTTPException(status_code=404, detail="User not found")

@users_administration_router.post("/login", response_model=UserTokenSchema)
async def login(user: UserLoginSchema, session: SessionDep):
    try:
        return await UserService(UserRepository(session)).get_user_token(user.username, user.password)
    except UserNotFoundError as e:
        raise HTTPException(status_code=401, detail=str(e))