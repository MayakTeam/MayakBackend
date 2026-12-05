# src/repositories/users.py
from sqlalchemy import select

from src.models import UserModel
from src.repositories.base import BaseRepository


class UserRepository(BaseRepository[UserModel]):
    model = UserModel

    async def get_by_username(self, username: str) -> UserModel | None:
        return await self.session.scalar(
            select(self.model).where(self.model.username == username)
        )

    async def list_by_workshop(self, workshop_id: int) -> list[UserModel]:
        result = await self.session.scalars(
            select(self.model).where(self.model.default_workshop_id == workshop_id)
        )
        return list(result)