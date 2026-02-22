from jose import jwt
from datetime import datetime, timedelta
from fastapi import Response
from config import settings
from typing import Optional

class AuthService:
    @staticmethod
    def create_token(user_id: str) -> str:
        payload = {
            "sub": user_id,
            "exp": datetime.utcnow() + timedelta(minutes=settings.JWT_EXPIRE_MINUTES)
        }
        return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALG)

    @staticmethod
    def verify_token(token: str) -> Optional[dict]:
        try:
            return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])
        except jwt.JWTError:
            return None

    @staticmethod
    def set_auth_cookie(response: Response, token: str):
        response.set_cookie(
            key=settings.COOKIE_NAME,
            value=token,
            httponly=settings.COOKIE_HTTP_ONLY,
            secure=settings.COOKIE_SECURE,
            samesite="lax",
            max_age=settings.JWT_EXPIRE_MINUTES * 60
        )

    @staticmethod
    def remove_auth_cookie(response: Response):
        response.delete_cookie(settings.COOKIE_NAME)