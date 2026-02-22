import reflex as rx

from typing import Optional
from sqlmodel import Field

class Laboratorio(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    nombre:str
    cupo:str
    ubicacion_gps:str    
    direccion:str
    