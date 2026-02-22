from sqlmodel import SQLModel, Field
from typing import Optional
from pydantic import validator

class Usuario(SQLModel, table=True):
    id: Optional[str] = Field(default=None, primary_key=True, max_length=10)
    email: str = Field(..., regex=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    nombre: str = Field(..., min_length=2)
    contraseña_hash: str = Field(..., min_length=8)
    activo: bool = Field(default=True)

    # @validator("nombre")
    # def nombre_sin_numeros(cls, v):
    #     if any(c.isdigit() for c in v):
    #         raise ValueError("El nombre no puede contener números")
    #     return v