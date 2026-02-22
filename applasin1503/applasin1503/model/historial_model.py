import reflex as rx

from typing import Optional
from sqlmodel import Field

class Historial(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    fecha_evaluacion:str
    nota:int

    estudiante_id:int

    curso_id:int
    
    fecha_cierre:str


