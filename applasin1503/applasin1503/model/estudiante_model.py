import reflex as rx

from typing import Optional
from sqlmodel import Field

class Estudiante(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    nro_registro:str
    usuario_id:int | None = Field(default=None, foreign_key="persona.id")


