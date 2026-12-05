from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from sqlalchemy import JSON

class RoleCreateSchema(BaseModel):
    role_name: str = Field(min_length=3, max_length=50) 
    permissions: list[str]


class RoleResponseSchema(BaseModel):
    role_name: str
    role_rights: list[str]
    role_id: int

class GetRoleByIdSchema(BaseModel):
    id: int