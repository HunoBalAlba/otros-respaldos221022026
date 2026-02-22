from datetime import datetime, timedelta
from jose import jwt
from ..config import configuracion

def crear_token_acceso(datos: dict, expira_delta: timedelta = None) -> str:
    to_encode = datos.copy()
    expira = datetime.utcnow() + (expira_delta or timedelta(
        minutes=configuracion.JWT_TOKEN_EXPIRA_MINUTOS
    ))
    to_encode.update({"exp": expira})
    return jwt.encode(
        to_encode,
        configuracion.JWT_CLAVE_SECRETA,
        algorithm=configuracion.JWT_ALGORITMO
    )

def verificar_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            configuracion.JWT_CLAVE_SECRETA,
            algorithms=[configuracion.JWT_ALGORITMO]
        )
        return payload
    except Exception:
        return None