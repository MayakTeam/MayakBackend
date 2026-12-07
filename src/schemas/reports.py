from datetime import datetime
from pydantic import BaseModel


class ReportResponseSchema(BaseModel):
    id: int
    title: str
    description: str | None
    author_id: int
    status_id: int
    created_at: datetime
    last_updated_at: datetime


class ReportCreateSchema(BaseModel):
    title: str
    description: str | None
    status_id: int

class ReportUpdateSchema(BaseModel):
    title: str | None
    description: str | None
    status_id: int | None

class ReportQuerySchema(BaseModel):
    max_results: int = 10