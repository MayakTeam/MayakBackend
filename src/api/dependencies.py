from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.authentication import check_authentication
from src.database import get_session

SessionDep = Annotated[AsyncSession, Depends(get_session)]
UserLoginDep = Annotated[dict, Depends(check_authentication)]
