import random
import string
import hashlib
import secrets

def generate_token(length: int = 6) -> str:
    """Genera un token numérico aleatorio."""
    return ''.join(random.choices(string.digits, k=length))

def hash_password(password: str) -> str:
    """Hashea la contraseña usando SHA-256 con salt."""
    salt = secrets.token_hex(16)
    return hashlib.sha256(f"{password}{salt}".encode()).hexdigest()