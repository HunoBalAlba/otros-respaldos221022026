from sqlmodel import SQLModel, Field, create_engine, Session

# Configurar la conexión a la base de datos
#DATABASE_URL = "postgresql://usuario:contraseña@localhost:5432/app_educativa"
#DATABASE_URL = "postgresql://postgres:abc123@localhost:5432/app_educativa"
engine = create_engine("postgresql://postgres:abc123@localhost:5432/app_educativa")
#engine = create_engine(DATABASE_URL)

# Modelo de Usuario
class Usuario(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    ci:str
    nombres: str
    primer_apellido:str
    segundo_apellido:str
    email: str = Field(unique=True)
    contraseña: str
    tipo_usuario: str  # 'estudiante', 'docente', 'administrador'

# Crear las tablas en la base de datos
# def crear_tablas():
#     SQLModel.metadata.create_all(engine)

# Obtener una sesión de la base de datos
def obtener_sesion():
    return Session(engine)