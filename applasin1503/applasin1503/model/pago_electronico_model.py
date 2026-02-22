import reflex as rx

from typing import Optional
from sqlmodel import Field

class PagoElectronico(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    codigo_transaccion:str
    monto:float
    fecha:str    
    pago_id:int
    