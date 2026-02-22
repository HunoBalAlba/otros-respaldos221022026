import reflex as rx
from datetime import datetime
import bcrypt
from sqlmodel import Field, Column, DateTime
from typing import Optional
from uuid import UUID, uuid4

class Usuario(rx.Model, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre_usuario: str = Field(unique=True, index=True)
    email: str = Field(unique=True, index=True)
    contrasena_hash: Optional[str] = None
    es_admin: bool = Field(default=False)
    esta_activo: bool = Field(default=True)
    fecha_creacion: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime(timezone=True))
    )
    auth_google_id: Optional[str] = Field(default=None, unique=True)
    nombre_completo: Optional[str] = None
    foto_perfil: Optional[str] = None
    
    @staticmethod
    def hashear_contrasena(contrasena: str) -> str:
        return bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()
        
    def verificar_contrasena(self, contrasena: str) -> bool:
        return bcrypt.checkpw(
            contrasena.encode(), 
            self.contrasena_hash.encode()
        )