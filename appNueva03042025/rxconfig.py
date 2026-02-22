import reflex as rx
import os
from dotenv import load_dotenv

load_dotenv()


config = rx.Config(
    app_name="appNueva03042025",
    DATABASE_URL  = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}",
    TOKEN_EXPIRATION_SECONDS_SEND_EMAIL = int(os.getenv('TOKEN_EXPIRATION_SECONDS_SEND_EMAIL', 300)) ,                    
    # JWT
    JWT_CLAVE_SECRETA = os.getenv('JWT_CLAVE_SECRETA'),
    JWT_ALGORITMO = os.getenv('JWT_ALGORITMO'),
    JWT_TOKEN_EXPIRA_MINUTOS = int(os.getenv('JWT_TOKEN_EXPIRA_MINUTOS',30)),
    
    # Google OAuth
    GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID'),
    GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET'),
    
    # URLs
    BASE_URL = os.getenv('BASE_URL'),


    SMTP_SERVER=os.getenv('SMTP_SERVER'),
    SMTP_PORT=int(os.getenv('SMTP_PORT')),
    EMAIL_SENDER=os.getenv('EMAIL_SENDER'),
    EMAIL_PASSWORD=os.getenv('EMAIL_PASSWORD'),

    #  CONFIGURACION DE SUPERADMINNISTRADOR
    SUPER_ADMIN=os.getenv('SUPER_ADMIN'),
)