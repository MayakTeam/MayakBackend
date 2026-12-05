from sqlalchemy import select

from src.models import RoleModel
from src.repositories.base import BaseRepository


class RoleRepository(BaseRepository[RoleModel]):
    model = RoleModel

    async def get_by_name(self, name: str) -> RoleModel | None:
        return await self.session.scalar(
            select(self.model).where(self.model.name == name)
        )