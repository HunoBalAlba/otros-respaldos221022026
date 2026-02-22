from ..models.modelos_db import Usuario
from sqlmodel import SQLModel, create_engine
from ..config import configuracion

engine = create_engine(configuracion.DATABASE_URL)
SQLModel.metadata.create_all(engine)