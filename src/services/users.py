import datetime

from src.authentication import generate_jwt_token
from src.config import settings
from src.models import UserModel
from src.repositories.users import UserRepository
from src.schemas.users import UserCreateSchema, UserTokenSchema
from src.exceptions import UserNotFoundError, UsernameTakenError
from src.safety import hash_password, verify_password


class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def create_user(self, data: UserCreateSchema) -> UserModel:
        # Проверяем, есть ли пользователь с таким именем
        if await self.repo.get_by_username(data.username):
            raise UsernameTakenError()
        # Хэшируем пароль
        hashed = hash_password(data.password)
        # Сохраняем
        return await self.repo.create(UserModel(
            username = data.username,
            password_hash = hashed,
            role_id = data.role_id
        ))

    async def get_user_token(self, username: str, password: str) -> UserTokenSchema:
        user = await self.repo.get_by_username(username)
        if not user or not verify_password(password, user.password_hash):
            raise UserNotFoundError("Invalid username or password")

        a = await generate_jwt_token(
            username=user.username,
            user_id=user.id,
            role_id=user.role_id,
        )
        user.last_login_at = datetime.datetime.now(settings.timezone).replace(tzinfo=None)
        await self.repo.session.commit()
        return UserTokenSchema(access_token=a, token_type="bearer")

    async def get_user_by_username(self, username: str) -> UserModel:
        user = await self.repo.get_by_username(username)
        if not user:
            raise UserNotFoundError(f"User with username '{username}' not found")
        return user
