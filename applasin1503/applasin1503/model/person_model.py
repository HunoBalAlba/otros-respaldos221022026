import reflex as rx
from typing import Optional
from sqlmodel import  Field

class Persona(rx.Model, table=True):

    id:Optional[int] = Field(default=None, primary_key=True)
    ci:str
    nombre:str
    paterno :str
    materno :str
    sexo :str
    fecha_n:str