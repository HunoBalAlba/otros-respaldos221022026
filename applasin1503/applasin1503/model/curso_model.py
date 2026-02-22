import reflex as rx

from typing import Optional
from sqlmodel import Field

class Curso(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    instructor_id:int
    paralelo:str
    paquete_id:int    

    fecha_inicio:str
    duracion:str

    costo_id:int
    modalidad:str
    descripcion:str

    laboratorio_id:int
    horario:str
    estado:str


