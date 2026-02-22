from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # JWT
    JWT_SECRET: str = os.getenv("JWT_SECRET_KEY", "secret_fallback_32_bytes")
    JWT_ALG: str = os.getenv("JWT_ALGORITHM", "HS256")
    JWT_EXPIRE_MINUTES: int = int(os.getenv("JWT_EXPIRE_MINUTES", 30))
    
    # Cookies
    COOKIE_NAME: str = "auth_token"
    COOKIE_HTTP_ONLY: bool = True
    COOKIE_SECURE: bool = os.getenv("ENVIRONMENT") == "production"

settings = Settings()