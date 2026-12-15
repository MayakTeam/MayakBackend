import jwt
import datetime

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.config import settings

security = HTTPBearer(auto_error=True)

def verify_token(token: str):
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

def check_authentication(creds: HTTPAuthorizationCredentials = Depends(security)):
    if settings.debug_apply_any_bearer_tokens:
        # ВАЖНО: user с id=1 должен существовать в БД,
        # иначе /users/current и проверка прав упадут
        # В режиме отладки возвращаем фиктивный user_id
        return {"sub": "admin", "user_id": 1, "role_id": 1}  
    
    payload = verify_token(creds.credentials)
    return payload

async def generate_jwt_token(username: str, user_id: int, role_id: int) -> str:
    now = datetime.datetime.now(settings.timezone)
    payload = {
        "sub": username,
        "user_id": user_id,
        "role_id": role_id,
        "iat": now,
        "exp": now + datetime.timedelta(minutes=settings.user_access_token_ttl_minutes),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)