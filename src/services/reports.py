from src.exceptions import ReportNotFoundError
from src.models import ReportModel
from src.repositories.reports import ReportRepository
from src.schemas.reports import ReportCreateSchema, ReportQuerySchema, ReportUpdateSchema
from src.elastic import search_report_ids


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

    async def search_reports(self, query: str, limit: int = 20) -> list[ReportModel]:  # ← новый
        report_ids = await search_report_ids(query, limit)
        if not report_ids:
            return []

        reports = await self.repository.get_by_ids(report_ids)
        reports_by_id = {report.id: report for report in reports}
        # сохраняем порядок релевантности из Elasticsearch
        return [reports_by_id[rid] for rid in report_ids if rid in reports_by_id]