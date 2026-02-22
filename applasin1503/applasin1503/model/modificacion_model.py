import reflex as rx

from typing import Optional
from sqlmodel import Field

class PersonaUsuario(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    tipo:str
    usuario_id:int
    
    tabla:str    
    registro_id:str
    fecha_modificacion:str
    