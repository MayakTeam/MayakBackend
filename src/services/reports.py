from src.exceptions import ReportNotFoundError
from src.repositories.reports import ReportRepository
from src.schemas.reports import ReportCreateSchema, ReportQuerySchema, ReportUpdateSchema


class ReportService:
    def __init__(self, repository: ReportRepository):
        self.repository = repository

    async def create_report(self, user_id: str, report_data: ReportCreateSchema):
        return await self.repository.create_report(user_id, report_data)

    async def get_report_by_id(self, report_id: int):
        report = await self.repository.get_by_id(report_id)
        if not report:
            raise ReportNotFoundError(f"Report with ID {report_id} not found")
        return report

    async def get_reports_by_query(self, query: ReportQuerySchema):
        return await self.repository.get_reports(query.max_results)

    async def update_report(self, report_id: int, report_data: ReportUpdateSchema):
        report = await self.repository.get_by_id(report_id)
        if not report:
            raise ReportNotFoundError(f"Report with ID {report_id} not found")
        return await self.repository.update_report(report_id, report_data)

    async def delete_report(self, report_id: int):
        report = await self.repository.delete_report(report_id)
        if report is None:
            raise ReportNotFoundError(f"Report with ID {report_id} not found")
        return report