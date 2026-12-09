from fastapi import APIRouter, Depends, HTTPException

from src.api.dependencies import SessionDep
from src.authentication import check_authentication
from src.schemas.comments import CommentCreateSchema, CommentResponseSchema
from src.services.comments import CommentService, CommentNotFoundError, ForbiddenError

from src.repositories.comments import CommentRepository

comments_router = APIRouter(
    tags=["Comments"],
    dependencies=[Depends(check_authentication)],  # как у reports
)


def get_service(session: SessionDep) -> CommentService:
    return CommentService(CommentRepository(session))


@comments_router.post(
    "/reports/{report_id}/comments",
    response_model=CommentResponseSchema,
    status_code=201,
)
async def create_comment(
    report_id: int,
    data: CommentCreateSchema,
    payload=Depends(check_authentication),
    service: CommentService = Depends(get_service),
):
    return await service.create(report_id, payload["user_id"], data)


@comments_router.get(
    "/reports/{report_id}/comments", response_model=list[CommentResponseSchema]
)
async def get_comments(report_id: int, service: CommentService = Depends(get_service)):
    return await service.repo.list_by_report(report_id)


@comments_router.delete("/comments/{comment_id}", status_code=204)
async def delete_comment(
    comment_id: int,
    payload=Depends(check_authentication),
    service: CommentService = Depends(get_service),
):
    try:
        await service.delete(
            comment_id, int(payload["sub"]), is_admin=payload.get("role_id") == 1
        )
    except CommentNotFoundError:
        raise HTTPException(404, "Комментарий не найден")
    except ForbiddenError:
        raise HTTPException(403, "Нельзя удалить чужой комментарий")
