import reflex as rx

from typing import Optional
from sqlmodel import Field

class CertificadoEstudianteHistorial(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    codigo_certificado:str
    
    historial_id:int
    fecha_evaluacion:str
    fecha_cierre:str
    nota:int
    ######################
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
    
    #id_estudiante: int
    #estudiante_id:int
    nro_registro:str
    usuario_id:int 

  
    ############################### curso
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
    
    ##########paquete
    paquete_id:int 
    titulo:str
    nivel:str
    nombre_archivo:str    
    descripcion_p:str
    nombre_logo:str
    
    #laboratorio
    laboratorio_id:int
    nombre_lab:str
    cupo:str
    ubicacion_gps:str    
    direccion:str

    #costo
    costo_id:int
    monto:str
    moneda:str
    descripcion_costo:str    
    
    



