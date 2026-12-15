from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Path, Query
from elasticsearch import ApiError, TransportError

from src.authentication import check_authentication
from src.api.dependencies import SessionDep, UserLoginDep
from src.repositories.reports import ReportRepository
from src.schemas.reports import ReportCreateSchema, ReportResponseSchema, ReportQuerySchema, ReportSearchQuerySchema, ReportUpdateSchema
from src.services.reports import ReportService

# Для взаимодействия с каким-нибудь отчётом нужно быть залогиненым в систему.
# Будем использовать токен авторизации, который будет передаваться в заголовке запроса.
# Для проверки этого токена будем использовать зависимоть, которую внедрили на уровне роутера.
reports_router = APIRouter(tags=["Reports"], dependencies=[Depends(check_authentication)])

# Create
@reports_router.post(
    "/reports",
    summary="Create a new report",
    response_model=ReportResponseSchema,
    status_code=201)
async def create_report(report: ReportCreateSchema, user: UserLoginDep, session: SessionDep):
    user_id = user["user_id"]
    
    try:
        report = await ReportService(ReportRepository(session)).create_report(user_id, report)
        return report
    except Exception as e:
        raise e

# Read
@reports_router.get(
    "/reports",
    summary="Get reports list",
    response_model=list[ReportResponseSchema],
    status_code=200,
)
async def get_reports(
    session: SessionDep,
    max_results: int = Query(10, ge=1, le=100),
):
    query = ReportQuerySchema(max_results=max_results)
    return await ReportService(ReportRepository(session)).get_reports_by_query(query)

@reports_router.get(
    "/reports/search",
    summary="Search reports by query with Elastic",
    response_model=list[ReportResponseSchema],
    status_code=200,
)
async def search_reports(
    query: Annotated[ReportSearchQuerySchema, Query()],
    session: SessionDep,
):
    try:
        return await ReportService(ReportRepository(session)).search_reports(
            query.q, query.limit
        )
    except (ApiError, TransportError) as e:
        raise HTTPException(status_code=503, detail=f"Search unavailable: {e}")


@reports_router.get(
    "/reports/{report_id}",
    summary="Get report by ID",
    response_model=ReportResponseSchema,
    status_code=200)
async def get_report(
    report_id: Annotated[int, Path(gt=0, description="The ID of the report to retrieve")],
    session: SessionDep
):
    try:
        report = await ReportService(ReportRepository(session)).get_report_by_id(report_id)
        return report
    except Exception as e:
        return {"error": str(e)}


# Update
@reports_router.put(
    "/reports/{report_id}",
    summary="Update report by ID",
    response_model=ReportResponseSchema,
    status_code=201)
async def update_report(report_id: Annotated[int, Path(gt=0, description="The ID of the report to update")],
    report_data: ReportUpdateSchema,
    session: SessionDep
):
    try:
        report = await ReportService(ReportRepository(session)).update_report(report_id, report_data)
        return report
    except Exception as e:
        return {"error": str(e)}


# Delete
@reports_router.delete(
    "/reports/{report_id}",
    summary="Delete report by ID",
    status_code=200)
async def delete_report(
    report_id: Annotated[int, Path(gt=0, description="The ID of the report to delete")],
    session: SessionDep):
    try:
        await ReportService(ReportRepository(session)).delete_report(report_id)
        return {"message": f"Report with ID {report_id} deleted successfully."}
    except Exception as e:
        return {"error": str(e)}