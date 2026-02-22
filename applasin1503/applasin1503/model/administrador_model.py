import reflex as rx

from typing import Optional
from sqlmodel import Field

class Administrador(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    usuario_id:int | None = Field(default=None, foreign_key="persona.id")


