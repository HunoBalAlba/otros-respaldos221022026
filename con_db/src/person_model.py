from sqlmodel import Field, Session, SQLModel, create_engine, select  

from typing import Optional
from sqlmodel import  Field

class Persona(SQLModel, table=True):

    id_persona:Optional[int] = Field(default=None, primary_key=True)
    ci:str
    nombre:str
    paterno :str
    materno :str
    sexo :str
    fecha_nac:str