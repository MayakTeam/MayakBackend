from datetime import datetime
from pydantic import BaseModel, Field


class ReportResponseSchema(BaseModel):
    id: int
    title: str
    description: str | None
    author_id: int
    status_id: int
    created_at: datetime
    last_updated_at: datetime


class ReportCreateSchema(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    description: str = Field(min_length=1)
    status_id: int


class ReportUpdateSchema(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    description: str | None = None
    status_id: int | None = None


class ReportQuerySchema(BaseModel):
    max_results: int = 10


class ReportSearchQuerySchema(BaseModel):   # ← новый
    q: str = Field(min_length=1, max_length=500, description="Поисковый запрос")
    limit: int = Field(default=20, ge=1, le=100)