import reflex as rx

from typing import Optional
from sqlmodel import Field

class Usuario(rx.Model,table=True):
    id: Optional[int]= Field(default=None, primary_key=True)
    password:str
    username:str
    email:str  
    direccion:str
    celular:str
    persona_id: int | None = Field(default=None, foreign_key="persona.id")
    tipo_u:str




    