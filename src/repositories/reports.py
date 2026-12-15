from sqlalchemy import select

from src.models import ReportModel
from src.repositories.base import BaseRepository
from src.schemas.reports import ReportUpdateSchema, ReportCreateSchema


class ReportRepository(BaseRepository[ReportModel]):
    model = ReportModel

    async def create_report(self, user_id: int, report_data: ReportCreateSchema) -> ReportModel:
        report = ReportModel(author_id=user_id, **report_data.model_dump())
        self.session.add(report)
        await self.session.commit()
        await self.session.refresh(report)
        return report

    async def list_by_user(self, user_id: int) -> list[ReportModel]:
        result = await self.session.scalars(
            select(self.model).where(self.model.author_id == user_id)
        )
        return list(result)
    
    async def get_reports(self, max_results: int) -> list[ReportModel]:
        result = await self.session.scalars(
            select(self.model).limit(max_results)
        )
        return list(result)
    
    async def get_by_ids(self, report_ids: list[int]) -> list[ReportModel]:
        if not report_ids:
            return []
        result = await self.session.scalars(
            select(self.model).where(self.model.id.in_(report_ids))
        )
        return list(result)
    
    async def update_report(self, report_id: int, report_data: ReportUpdateSchema) -> ReportModel:
        report = await self.get_by_id(report_id)
        if not report:
            return None
        
        for key, value in report_data.model_dump(exclude_unset=True).items():
            setattr(report, key, value)
        
        await self.session.commit()
        await self.session.refresh(report)
        return report
    
    async def delete_report(self, report_id: int) -> None:
        report = await self.get_by_id(report_id)
        if report:
            await self.session.delete(report)
            await self.session.commit()
            return report
        else:
            return None