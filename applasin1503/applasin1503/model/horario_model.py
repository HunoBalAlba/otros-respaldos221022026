import reflex as rx

from typing import Optional
from sqlmodel import Field

class Horario(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    hora_inicio:str
    hora_final:str
    dias:str    
    