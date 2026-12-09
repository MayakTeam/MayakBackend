from sqlalchemy import select
from src.models import CommentModel
from src.repositories.base import BaseRepository

class CommentRepository(BaseRepository[CommentModel]):
    model = CommentModel

    async def list_by_report(self, report_id: int) -> list[CommentModel]:
        result = await self.session.scalars(
            select(self.model)
            .where(self.model.report_id == report_id)
            .order_by(self.model.created_at)
        )
        return list(result)