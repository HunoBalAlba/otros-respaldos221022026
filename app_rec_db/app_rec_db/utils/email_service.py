import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

async def send_reset_email(to_email: str, token: str):
    """Envía el email con el token de recuperación."""
    # Configuración del servidor SMTP
    SMTP_CONFIG = {
        "hostname": "smtp.gmail.com",
        "port": 587,
        "username": "tu_email@gmail.com",
        "password": "tu_password_de_aplicacion"
    }
    
    # Crear el mensaje
    message = MIMEMultipart()
    message["From"] = SMTP_CONFIG["username"]
    message["To"] = to_email
    message["Subject"] = "Recuperación de Contraseña"
    
    body = f"""
    Se ha solicitado un cambio de contraseña para su cuenta.
    
    Su token de verificación es: {token}
    
    Este token expirará en 15 minutos.
    
    Si no solicitó este cambio, ignore este mensaje.
    """
    
    message.attach(MIMEText(body, "plain"))
    
    # Enviar el email
    try:
        await aiosmtplib.send(
            message,
            hostname=SMTP_CONFIG["hostname"],
            port=SMTP_CONFIG["port"],
            username=SMTP_CONFIG["username"],
            password=SMTP_CONFIG["password"],
            use_tls=True,
        )
    except Exception as e:
        print(f"Error enviando email: {e}")
        raise