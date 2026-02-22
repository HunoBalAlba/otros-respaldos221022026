import reflex as rx

from typing import Optional
from sqlmodel import Field

class DetalleInstructor(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    password:str
    username:str
    email:str    
    direccion:str
    estado:bool
    celular:str

    persona_id:int
    #usuario_id:int
    
    tipo_u:str

    ci:str
    nombre:str
    paterno :str
    materno :str
    sexo :str
    fecha_n :str
    
    id_instructor: int
    usuario_id:int 
    enlace_cv:str
    nro_contrato:str
    





