import reflex as rx

from typing import Optional
from sqlmodel import Field

class Pago(rx.Model,table=True):
    id: Optional[int]=Field(default=None,primary_key=True)
    saldo:str
    token:str
    pago_total:str    
    