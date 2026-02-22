
import reflex as rx
from typing import List, Optional
import sqlmodel
from datetime import datetime, timedelta
from uuid import UUID, uuid4

import json

from sqlmodel import Relationship,Field, create_engine, Session,select
from .modelos_db import Persona, Usuario,Rol,Costo

# class PersonaUsuarioRol():
#     # persona:Persona
#     # usuario:Usuario
#     def __init__(self,persona:Persona,usuario:Usuario):
#         self.persona=persona
#         self.usuario=persona
#     def obtener_persona(self)->Persona:
#         return self.persona
#     def obtener_usuario(self)->Usuario:
#         return self.usuario

class PersonaUsuarioRol(rx.Model, table=True):
    id_persona: UUID = Field(default_factory=uuid4, primary_key=True)
    ci_persona: str
    nombres_persona: str
    paterno_persona: str | None = None
    materno_persona: str | None = None
    genero_persona: str
    celular_persona:str
    esta_eliminado_persona: bool = Field(default=False)
    fecha_registro_persona: datetime
    esta_modificado_persona: bool = Field(default=False)
    registrador_id_persona: Optional[UUID] = None
    registro_id_persona: Optional[UUID] = None

    #tabla usuario

    id_usuario: UUID
    foto_perfil_usuario: Optional[bytes] = None
    #persona_id_usuario: UUID = Field(foreign_key="persona.id")
    correo_usuario: str
    contrasena_usuario: str
    esta_activo_usuario: bool

    esta_eliminado_usuario: bool = Field(default=False)
    # fecha_registro_usuario: datetime
    # esta_modificado_usuario: bool = Field(default=False)
    # registrador_id_usuario: Optional[UUID] =None
    # registro_id_usuario: Optional[UUID] = None


    #  UsuarioTieneRol(rx.Model, table=True):
    id_usuario_tiene_rol: Optional[UUID] = None

    # tabla rol
    id_rol: Optional[UUID] = None
    tipo_usuario_rol: str

######################## 
class PersonaUsuarioAdministrador(rx.Model, table=True):
    id_persona: UUID = Field(default_factory=uuid4, primary_key=True)
    ci_persona: str
    nombres_persona: str
    paterno_persona: str | None = None
    materno_persona: str | None = None
    genero_persona: str
    celular_persona:str
    esta_eliminado_persona: bool = Field(default=False)
    fecha_registro_persona: datetime
    esta_modificado_persona: bool = Field(default=False)
    registrador_id_persona: Optional[UUID] = None
    registro_id_persona: Optional[UUID] = None

    #tabla usuario

    id_usuario: UUID
    foto_perfil_usuario: Optional[bytes] = None
    #persona_id_usuario: UUID = Field(foreign_key="persona.id")
    correo_usuario: str
    contrasena_usuario: str
    esta_activo_usuario: bool

    esta_eliminado_usuario: bool = Field(default=False)
    # fecha_registro_usuario: datetime
    # esta_modificado_usuario: bool = Field(default=False)
    # registrador_id_usuario: Optional[UUID] =None
    # registro_id_usuario: Optional[UUID] = None


    #  UsuarioTieneRol(rx.Model, table=True):
    id_usuario_tiene_rol: Optional[UUID] = None

    # tabla rol
    id_rol: Optional[UUID] = None
    tipo_usuario_rol: str

    ### atributos de administrador
    turno_trabajo: str


class PersonaUsuarioEstudiante(rx.Model, table=True):
    id_persona: UUID = Field(default_factory=uuid4, primary_key=True)
    ci_persona: str
    nombres_persona: str
    paterno_persona: str | None = None
    materno_persona: str | None = None
    genero_persona: str
    celular_persona:str
    esta_eliminado_persona: bool = Field(default=False)
    fecha_registro_persona: datetime
    esta_modificado_persona: bool = Field(default=False)
    registrador_id_persona: Optional[UUID] = None
    registro_id_persona: Optional[UUID] = None

    #tabla usuario

    id_usuario: UUID
    foto_perfil_usuario: Optional[bytes] = None
    #persona_id_usuario: UUID = Field(foreign_key="persona.id")
    correo_usuario: str
    contrasena_usuario: str
    esta_activo_usuario: bool

    esta_eliminado_usuario: bool = Field(default=False)
    # fecha_registro_usuario: datetime
    # esta_modificado_usuario: bool = Field(default=False)
    # registrador_id_usuario: Optional[UUID] =None
    # registro_id_usuario: Optional[UUID] = None


    #  UsuarioTieneRol(rx.Model, table=True):
    id_usuario_tiene_rol: Optional[UUID] = None

    # tabla rol
    id_rol: Optional[UUID] = None
    tipo_usuario_rol: str

    ### atributos de estudiante
    nro_registro_estudiante: str

class PersonaUsuarioInstructor(rx.Model, table=True):
    id_persona: UUID = Field(default_factory=uuid4, primary_key=True)
    ci_persona: str
    nombres_persona: str
    paterno_persona: str | None = None
    materno_persona: str | None = None
    genero_persona: str
    celular_persona:str
    esta_eliminado_persona: bool = Field(default=False)
    fecha_registro_persona: datetime
    esta_modificado_persona: bool = Field(default=False)
    registrador_id_persona: Optional[UUID] = None
    registro_id_persona: Optional[UUID] = None

    #tabla usuario

    id_usuario: UUID
    foto_perfil_usuario: Optional[bytes] = None
    #persona_id_usuario: UUID = Field(foreign_key="persona.id")
    correo_usuario: str
    contrasena_usuario: str
    esta_activo_usuario: bool

    esta_eliminado_usuario: bool = Field(default=False)
    # fecha_registro_usuario: datetime
    # esta_modificado_usuario: bool = Field(default=False)
    # registrador_id_usuario: Optional[UUID] =None
    # registro_id_usuario: Optional[UUID] = None


    #  UsuarioTieneRol(rx.Model, table=True):
    id_usuario_tiene_rol: Optional[UUID] = None

    # tabla rol
    id_rol: Optional[UUID] = None
    tipo_usuario_rol: str

    ### atributos de instructotr
    especialidad: str
    enlace_cv :str
    nro_contrato :str


###########################################

class LaboratorioUbicacionGps(rx.Model, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    cupo: int
    nombre: str
    direccion: str
    ubicacion_gps_id: UUID = Field(foreign_key="ubicacion_gps.id")
    #ubicacion_gps: UbicacionGps = Relationship()

    #id: UUID = Field(default_factory=uuid4, primary_key=True)
    latitud_ubicacion_gps: str
    longitud_ubicacion_gps: str
    fecha_hora_registro_ubicacion_gps: datetime
    descripcion_ubicacion_gps: str


class PaqueteArchivo(rx.Model, table=True):

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    titulo :str
    nivel :str
    descripcion :str


    nombre_archivo_logo:str=""
    nombre_archivo_img_portada:str=""
    nombre_archivo_contenido:str=""
    nombre_archivo_video:str=""

    paquete_archivo_id_logo_id:Optional[UUID] = None
    paquete_archivo_id_portada_id:Optional[UUID] = None
    paquete_archivo_id_contenido_id:Optional[UUID] = None
    paquete_archivo_id_video_id:Optional[UUID] = None
    
    # mis_archivos_multimedia: Optional[str] = Field(default="{}")

    # def set_mis_archivos_multimedia(self, data: dict):
    #     self.mis_archivos_multimedia = json.dumps(data)

    # def get_mis_archivos_multimedia(self) -> dict:
    #     return json.loads(self.mis_archivos_multimedia or "{}")
class CursoPublicadoTienePaquete(rx.Model, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    paralelo:str
    duracion:str
	
    fecha_inicio:str
    fecha_conclucion : str
	
    horas_por_dia :str
    modalidad  :str
    descripcion :str	

    esta_cerrado :bool

    costo_id  : Optional[UUID] = None
    paquete_id : Optional[UUID] = None
    institucion_id : Optional[UUID] = None
    instructor_id : Optional[UUID] = None

    #     #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool=False
    fecha_hora_registro:datetime
    esta_modificado: bool=False
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None
    # #  --------------          atributos de paquete
    paquete_titulo :str
    paquete_nivel :str
    paquete_descripcion :str


    paquete_nombre_archivo_logo:str=""
    paquete_nombre_archivo_img_portada:str=""
    paquete_nombre_archivo_contenido:str=""
    paquete_nombre_archivo_video:str=""

    paquete_archivo_id_logo_id:Optional[UUID] = None
    paquete_archivo_id_portada_id:Optional[UUID] = None
    paquete_archivo_id_contenido_id:Optional[UUID] = None
    paquete_archivo_id_video_id:Optional[UUID] = None

    # #-------------------- atributos de Instructor
    id_persona: UUID = Field(default_factory=uuid4, primary_key=True)
    ci_persona: str
    nombres_persona: str
    paterno_persona: str | None = None
    materno_persona: str | None = None
    genero_persona: str
    celular_persona:str
    esta_eliminado_persona: bool = Field(default=False)
    fecha_registro_persona: datetime
    esta_modificado_persona: bool = Field(default=False)
    registrador_id_persona: Optional[UUID] = None
    registro_id_persona: Optional[UUID] = None

    #tabla usuario

    id_usuario: UUID
    foto_perfil_usuario: Optional[bytes] = None
    #persona_id_usuario: UUID = Field(foreign_key="persona.id")
    correo_usuario: str
    contrasena_usuario: str
    esta_activo_usuario: bool

    esta_eliminado_usuario: bool = Field(default=False)
    # fecha_registro_usuario: datetime
    # esta_modificado_usuario: bool = Field(default=False)
    # registrador_id_usuario: Optional[UUID] =None
    # registro_id_usuario: Optional[UUID] = None


    #  UsuarioTieneRol(rx.Model, table=True):
    id_usuario_tiene_rol: Optional[UUID] = None

    # tabla rol
    id_rol: Optional[UUID] = None
    tipo_usuario_rol: str

    ### atributos de instructotr
    especialidad: str
    enlace_cv :str
    nro_contrato :str

    # #-----------------------  atributos de curso_tiene_laboratorio_horario

    # #--------------------   atributos de Institucion

    # #--------------------    atributos de  Costo
    
