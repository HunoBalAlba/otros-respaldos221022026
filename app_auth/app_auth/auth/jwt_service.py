from jose import jwt
from datetime import datetime, timedelta
from ..config import settings

def create_token(username: str) -> str:
    
    expire = datetime.utcnow() + timedelta(minutes=settings.JWT_EXPIRE)
    print("**********************************                ******************")
    print(settings.JWT_SECRET)
    print(settings.JWT_ALG)
    return jwt.encode(
        {"sub": username, "exp": expire},
        settings.JWT_SECRET,
        algorithm=settings.JWT_ALG
    )

def verify_token(token: str) -> bool:
    try:
        jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[settings.JWT_ALG]
        )
        return True
    except jwt.JWTError:
        return False