from src.models import CommentModel
from src.repositories.comments import CommentRepository
from src.schemas.comments import CommentCreateSchema
from src.exceptions import CommentNotFoundError, ForbiddenError


class CommentService:
    def __init__(self, repo: CommentRepository):
        self.repo = repo

    async def create(self, report_id: int, author_id: int,
                     data: CommentCreateSchema) -> CommentModel:
        return await self.repo.create(CommentModel(
            report_id=report_id, author_id=author_id, text=data.text
        ))

    async def delete(self, comment_id: int, user_id: int,
                     is_admin: bool) -> None:
        comment = await self.repo.get_by_id(comment_id)
        if not comment:
            raise CommentNotFoundError()
        if not is_admin and comment.author_id != user_id:
            raise ForbiddenError()
        await self.repo.delete(comment)