from typing import List, Optional
from sqlmodel import Field
import reflex as rx
from typing import Optional
from sqlmodel import  Field

import sqlmodel

import reflex as rx

#from ..model.administrador_model import Administrador
#from estudiante_model import Estudiante
#from instructor_model import Instructor
#from person_model import Persona
#from ..model.usuario_model import Usuario


class Registro(rx.Model, table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    administrador_id: int = sqlmodel.Field(foreign_key="administrador.id")
    usuario_id: int = sqlmodel.Field(foreign_key="usuario.id")
    fecha_r: str
    #estado:str

    #lista_administradores: List[Administrador] = []
    #lista_usuarios: List[Usuario] = []