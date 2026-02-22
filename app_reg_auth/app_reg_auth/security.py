from passlib.hash import bcrypt
import secrets
from datetime import datetime, timedelta
import reflex as rx

class SecurityManager:
    @staticmethod
    def hash_password(password: str) -> str:
        return bcrypt.hash(password)
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        return bcrypt.verify(password, hashed)
    
    @staticmethod
    def generate_csrf_token() -> str:
        return secrets.token_urlsafe(32)