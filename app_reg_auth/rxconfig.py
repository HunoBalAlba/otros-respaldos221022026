
import reflex as rx
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configuración de la aplicación
config = rx.Config(
    # Configuración básica de la aplicación
    app_name="app_reg_auth", #[(1)](https://reflex.dev/docs/api-reference/config)
    db_url=os.getenv("DB_URL"),# [(1)](https://reflex.dev/docs/api-reference/config)

    # Configuración del frontend
    frontend_port=int(os.getenv("FRONTEND_PORT", "3000")), #[(1)](https://reflex.dev/docs/api-reference/config)
    deploy_url=os.getenv("DEPLOY_URL", "http://localhost:3000"),# [(1)](https://reflex.dev/docs/api-reference/config)

    # Configuración del backend
    backend_port=int(os.getenv("BACKEND_PORT", "8000")), #[(1)](https://reflex.dev/docs/api-reference/config)
    api_url=os.getenv("API_URL", "http://localhost:8000"), #[(1)](https://reflex.dev/docs/api-reference/config)
    backend_host="0.0.0.0", #[(1)](https://reflex.dev/docs/api-reference/config)

    # Configuración de la base de datos
    #db_url=os.getenv("DB_URL"), #[(1)](https://reflex.dev/docs/api-reference/config)

    # Configuración de Redis (opcional)
    redis_url=os.getenv("REDIS_URL"), #[(1)](https://reflex.dev/docs/api-reference/config)

    # Configuración de CORS
    cors_allowed_origins=["*"], #[(1)](https://reflex.dev/docs/api-reference/config)

    # Otras configuraciones
    telemetry_enabled=False, #[(1)](https://reflex.dev/docs/api-reference/config)
) #[(1)](https://reflex.dev/docs/api-reference/config)

# Variables de entorno adicionales que no son parte de rx.Config
class Env:
    # Configuración de Google OAuth
    GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "")
    GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "")
    REDIRECT_URI = os.getenv("REDIRECT_URI", "http://localhost:3000/oauth/callback")

    # Configuración de JWT
    SECRET_KEY = os.getenv("SECRET_KEY", "")
    ALGORITHM = os.getenv("ALGORITHM", "HS256")

    # Configuración de Email
    EMAIL_HOST = os.getenv("EMAIL_HOST", "smtp.gmail.com")
    EMAIL_PORT = int(os.getenv("EMAIL_PORT", "587"))
    EMAIL_USER = os.getenv("EMAIL_USER", "")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")
    EMAIL_FROM_NAME = os.getenv("EMAIL_FROM_NAME", "")

# Exportar las configuraciones
env = Env()