import subprocess
from datetime import datetime
import os

def backup_database():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"backup_{timestamp}.sql"
    
    # Configuración desde variables de entorno
    db_name = os.getenv("DB_NAME")
    db_user = os.getenv("DB_USER")
    db_host = os.getenv("DB_HOST")
    
    try:
        subprocess.run([
            "pg_dump",
            "-h", db_host,
            "-U", db_user,
            "-d", db_name,
            "-f", backup_file
        ], check=True)
        print(f"Backup creado: {backup_file}")
    except subprocess.CalledProcessError as e:
        print(f"Error en backup: {e}")