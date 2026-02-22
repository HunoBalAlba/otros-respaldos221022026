import reflex as rx

from typing import Optional
from sqlmodel import Field

class Certificado(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    codigo_certificado:str
    
    historial_id:int

