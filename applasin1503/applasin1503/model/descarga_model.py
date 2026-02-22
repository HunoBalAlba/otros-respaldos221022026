import reflex as rx

from typing import Optional
from sqlmodel import Field

class Descarga(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    fecha:str
    
    estudiante_id:int

    certificado_id:int

    

