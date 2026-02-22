from datetime import datetime, timedelta
from jose import jwt
#from ..config import configuracion
from rxconfig import config
JWT_TOKEN_EXPIRA_MINUTOS=config.JWT_TOKEN_EXPIRA_MINUTOS
JWT_CLAVE_SECRETA=config.JWT_CLAVE_SECRETA
JWT_ALGORITMO=config.JWT_ALGORITMO

def crear_token_acceso(datos: dict, expira_delta: timedelta = None) -> str:
    to_encode = datos.copy()
    expira = datetime.utcnow() + (expira_delta or timedelta(
        minutes=JWT_TOKEN_EXPIRA_MINUTOS
    ))
    to_encode.update({"exp": expira})
    return jwt.encode(
        to_encode,
        JWT_CLAVE_SECRETA,
        algorithm=JWT_ALGORITMO
    )

def verificar_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            JWT_CLAVE_SECRETA,
            algorithms=[JWT_ALGORITMO]
        )
        return payload
    except Exception:
        return None