import reflex as rx

from typing import Optional
from sqlmodel import Field

class DetalleEstudianteInscrito(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    password:str
    username:str
    email:str    
    direccion:str
    #estado:bool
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
    
    id_estudiante: int
    nro_registro:str
    usuario_id:int 

    ##### inscripcion
    inscripcion_id:int
    fecha_inscripcion:str

    pago_id:int
    saldo:str
    token:str
    pago_total:str  

    #estudiante_id:int  
    ######################     Curso  
    curso_id:int

    ####  historial
    historial_id:int
    fecha_evaluacion:str
    nota:int
    #estudiante_id:int
    #curso_id:int
    fecha_cierre:str









