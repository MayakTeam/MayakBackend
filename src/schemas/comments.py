from datetime import datetime
from pydantic import BaseModel, Field

class CommentCreateSchema(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

class CommentResponseSchema(BaseModel):
    id: int
    report_id: int
    author_id: int
    text: str
    created_at: datetime