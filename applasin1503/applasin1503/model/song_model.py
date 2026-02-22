import reflex as rx
from typing import Optional
from sqlmodel import  Field

class SongModel(rx.Model, table=True):

    id:Optional[int] = Field(default=None, primary_key=True)
    titulo:str
    iniciales:str
    genero :str

