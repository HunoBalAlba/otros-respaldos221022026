import reflex as rx

from typing import Optional
from sqlmodel import Field

class Paquete(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    titulo:str
    nivel:str
    nombre_archivo:str    
    descripcion:str
    nombre_logo:str
    