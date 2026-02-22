import reflex as rx

from typing import Optional
from sqlmodel import Field

class DetalleInscripcion(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    
    fecha:str

    # pago ++++++++++++++++
    pago_id:int
    saldo:str
    token:str
    pago_total:str  

    #estudiante +++++++++++++++++
    estudiante_id:int    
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
    
    id_estudiante: int
    nro_registro:str
    usuario_id:int 

    #curso++++++++++++++++++
    curso_id:int
    paralelo:str

    fecha_inicio:str
    duracion:str

    modalidad:str
    descripcion:str

    
    horario:str
    estado:str

    ###### instructor
    instructor_id:int
    enlace_cv:str
    nro_contrato:str
    usuario_id:int 

    nombre_i:str
    paterno :str
    materno :str

    ##########paquete
    paquete_id:int 
    titulo:str
    nivel:str
    nombre_archivo:str    
    descripcion_p:str
    nombre_logo:str
    
    #laboratorio
    laboratorio_id:int
    nombre:str
    cupo:str
    ubicacion_gps:str    
    direccion:str

    #costo
    costo_id:int
    monto:str
    moneda:str
    descripcion_costo:str    
    
    
    #fecha:str