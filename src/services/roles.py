from src.models import RoleModel
from src.repositories.roles import RoleRepository
from src.schemas.roles import RoleCreateSchema

class RoleService:
    def __init__(self, repo: RoleRepository):
        self.repo = repo
    
    async def create_role(self, data: RoleCreateSchema) -> RoleModel:
        existing = await self.repo.get_by_name(data.role_name)
        if existing:
            return existing
        
        return await self.repo.create(RoleModel(name=data.role_name, permissions=data.permissions))