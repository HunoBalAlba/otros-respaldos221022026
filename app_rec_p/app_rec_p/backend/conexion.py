from ..models.modelos import Usuario
from sqlmodel import SQLModel, create_engine
from ..config import Configuracion

engine = create_engine(Configuracion.BD_URL,
                       #echo=True  # Para ver las consultas SQL en consola
                       )
SQLModel.metadata.create_all(engine)