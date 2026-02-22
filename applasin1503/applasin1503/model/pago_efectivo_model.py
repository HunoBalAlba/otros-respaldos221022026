import reflex as rx

from typing import Optional
from sqlmodel import Field

class PagoEfectivo(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    pago_efectivo_id:int
    pago_id:str
    monto:float    
    fecha:str
    