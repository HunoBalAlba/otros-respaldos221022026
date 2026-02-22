
import reflex as rx
from datetime import datetime
from typing import Optional
from uuid import UUID
from sqlmodel import Field

class Usuario(rx.Model, table=True):
    """Modelo de usuario para la base de datos."""
    
    # Identificador único
    id: UUID = Field(
        default=None,
        primary_key=True,
        nullable=False,
        sa_column_kwargs={"server_default": "gen_random_uuid()"}
    )
    
    # Datos de usuario
    correo: str = Field(unique=True, index=True, nullable=False)
    contrasena_hash: str = Field(nullable=False)
    
    # Campos para recuperación de contraseña
    token_recuperacion: Optional[str] = Field(default=None, max_length=6)
    token_expiracion: Optional[datetime] = Field(default=None)
    intentos_recuperacion: int = Field(default=0)
    ultimo_intento: Optional[datetime] = Field(default=None)
    
    # Timestamps
    fecha_creacion: datetime = Field(
        default=None,
        sa_column_kwargs={"server_default": "CURRENT_TIMESTAMP"}
    )
    fecha_actualizacion: datetime = Field(
        default=None,
        sa_column_kwargs={"server_default": "CURRENT_TIMESTAMP"}
    )

    class Config:
        """Configuración del modelo."""
        from_attributes = True