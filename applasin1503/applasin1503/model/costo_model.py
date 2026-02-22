import reflex as rx

from typing import Optional
from sqlmodel import Field

class Costo(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    monto:str
    moneda:str
    descripcion:str    
    