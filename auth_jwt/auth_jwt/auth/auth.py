from jose import jwt, JWTError
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from ..config import settings

def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(
        minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
    ))
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )

@rx.event(background=True)
async def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )
        if datetime.utcnow() > datetime.fromtimestamp(payload["exp"]):
            return {"valid": False, "reason": "expired"}
        return {"valid": True, "payload": payload}
    except JWTError:
        return {"valid": False, "reason": "invalid"}