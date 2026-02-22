import reflex as rx
import os
from dotenv import load_dotenv

load_dotenv()


config = rx.Config(
    app_name="app_recuperar_c",
    db_url = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}",
    a_token_expiration_seconds = int(os.getenv('TOKEN_EXPIRATION_SECONDS_SEND_EMAIL', 300)) ,
      # valor por defecto de 300 segundos (5 minutos)
    # Configuración de Email
    SMTP_SERVER=os.getenv('SMTP_SERVER'),
    SMTP_PORT=int(os.getenv('SMTP_PORT')),
    EMAIL_SENDER=os.getenv('EMAIL_SENDER'),
    EMAIL_PASSWORD=os.getenv('EMAIL_PASSWORD'),


)



# class Configuracion(rx.Config):
#     """Configuración de la aplicación."""
#     nombre_app = "recuperacion_contrasena"
#     db_url = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"

# class Configuracion(rx.Config):
#     """Configuración de la aplicación."""
#     nombre_app = "recuperacion_contrasena"
#     db_url = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
#     token_expiration_seconds = int(os.getenv('TOKEN_EXPIRATION_SECONDS', 300))  # valor por defecto de 300 segundos (5 minutos)