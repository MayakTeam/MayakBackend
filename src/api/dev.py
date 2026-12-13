from fastapi import APIRouter

from src.database import Base, engine, get_session
from src import models
from src.repositories.roles import RoleRepository
from src.services.roles import RoleService
from src.schemas.roles import RoleCreateSchema
from src.api.dependencies import SessionDep

developer_router = APIRouter(tags=["Developer"])

@developer_router.post("/destroy_db", status_code=201, summary="Delete the database", description="Drops all tables in the database.")
async def destroy_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    return {"message": "Database destroyed successfully."}


@developer_router.post("/init_db", status_code=201, summary="Initialize the database", description="Creates all tables in the database.")
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    return {"message": "Database initialized successfully."}

@developer_router.post("/init_db_roles", status_code=201, summary="Initialize the roles")
async def init_db_roles(session: SessionDep):
    service = RoleService(RoleRepository(session))
    roles = (
        ("admin", ["stats.all", "reports.all", "db.all"]),
        ("analyst", ["stats.all", "reports.read"]),
        ("worker_station", ["reports.create", "reports.read", "reports.update"])     
    )
    
    return [
        await service.create_role(RoleCreateSchema(role_name=name, permissions=rights))
        for name, rights in roles
    ]

@developer_router.post("/init_db_statuses", status_code=201, summary="Initialize the statuses of reports")
async def init_db_statuses(session: SessionDep):
    statuses = (
        "Draft",
        "Submitted",
        "InReview",
        "NeedsRevision",
        "PartiallyConfirmed",
        "Confirmed",
        "Rejected",
        "Cancelled",
        "Archived",
    )
    for item_name in statuses:
        session.add(models.StatusModel(name=item_name))
    await session.commit()
    
    return {"message": "Statuses initialized successfully."}
    