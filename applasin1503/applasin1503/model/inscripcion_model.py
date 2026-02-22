import reflex as rx

from typing import Optional
from sqlmodel import Field

class Inscripcion(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    pago_id:int
    fecha:str
    estudiante_id:int    
    curso_id:int
    
    #fecha:str