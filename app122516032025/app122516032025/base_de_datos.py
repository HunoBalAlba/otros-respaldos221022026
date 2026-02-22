from sqlmodel import SQLModel, create_engine, Session

# Configura la conexión a PostgreSQL
URL_BASE_DE_DATOS = "postgresql+psycopg2://usuario:contraseña@localhost:5432/nombre_bd"
motor = create_engine(URL_BASE_DE_DATOS, echo=True)

def obtener_sesion():
    """
    Obtiene una sesión de la base de datos.
    """
    with Session(motor) as sesion:
        yield sesion

def crear_tablas():
    """
    Crea las tablas en la base de datos si no existen.
    """
    SQLModel.metadata.create_all(motor)