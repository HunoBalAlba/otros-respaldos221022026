from sqlmodel import SQLModel, Field
from typing import Optional

class Estudiante(SQLModel, table=True):
    """
    Modelo de datos para representar a un estudiante.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    correo: str
    telefono: str

class Curso(SQLModel, table=True):
    """
    Modelo de datos para representar un curso.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    id_instructor: int = Field(foreign_key="instructor.id")

class Instructor(SQLModel, table=True):
    """
    Modelo de datos para representar a un instructor.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    correo: str

class Pago(SQLModel, table=True):
    """
    Modelo de datos para representar un pago.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    id_estudiante: int = Field(foreign_key="estudiante.id")
    monto: float
    metodo_pago: str  # "efectivo" o "electronico"