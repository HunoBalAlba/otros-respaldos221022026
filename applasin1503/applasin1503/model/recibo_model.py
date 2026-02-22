import reflex as rx
from typing import Optional
from sqlmodel import  Field

class Recibo(rx.Model, table=True):

    id:Optional[int] = Field(default=None, primary_key=True)
    nro_recibo:str
    razon_social:str
    nit:str
    fecha :str
	
    pago_id : int
    estudiante_id : int
    administrador_id : int