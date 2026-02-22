import reflex as rx

from typing import Optional
from sqlmodel import Field

class CertificadoCursoHistorial(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    codigo_certificado:str
    
    historial_id:int
    fecha_evaluacion:str
    nota:int

    estudiante_id:int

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
    

    #############################
    
    fecha_cierre:str



