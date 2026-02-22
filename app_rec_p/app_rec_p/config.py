import os
from datetime import timedelta

class Configuracion:
    # Configuración de la base de datos
    BD_URL = os.getenv("BD_URL", "postgresql://postgres:abc123@localhost/db_recuperacion")
    
    # Configuración de tokens
    # DURACION_TOKEN = timedelta(minutes=5)
    # MAX_INTENTOS = 3
    # VENTANA_INTENTOS = timedelta(minutes=15)
    
    # # Configuración del correo
    # SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
    # SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    # SMTP_USUARIO = os.getenv("SMTP_USUARIO")
    # SMTP_CLAVE = os.getenv("SMTP_CLAVE")

    DURACION_TOKEN = timedelta(minutes=5)  # 5 minutos de duración
    MAX_INTENTOS = 3
    VENTANA_INTENTOS = timedelta(minutes=15)
    
    # Configuración del correo
    SMTP_HOST = "smtp.gmail.com"
    SMTP_PORT = 587
    SMTP_USUARIO = "hunobalalba@gmail.com"
    SMTP_CLAVE = "gjqx qwtu yfpu uymn"


# SMTP_HOST=smtp.gmail.com
# SMTP_PORT=587
# SMTP_USUARIO=hunobalalba@gmail.com
# SMTP_CLAVE=gjqx qwtu yfpu uymn
#configuracion = Configuracion()