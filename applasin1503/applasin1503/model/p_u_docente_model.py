import reflex as rx

from typing import Optional
from sqlmodel import Field

class InstructorUsuarioPersona(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)

    enlace_cv:str
    nro_contrato:str
    usuario_id:int 

    password:str
    username:str
    email:str  
    direccion:str
    celular:str
    persona_id: int
    tipo_u:str

    ci:str
    nombre:str
    paterno :str
    materno :str
    sexo :str
    fecha_n :str
    ############## estudiante


