from sqlmodel import Session
from modelos import Estudiante

def crear_estudiante(sesion: Session, nombre: str, correo: str, telefono: str):
    """
    Crea un nuevo estudiante en la base de datos.

    Args:
        sesion (Session): Sesión de la base de datos.
        nombre (str): Nombre del estudiante.
        correo (str): Correo electrónico del estudiante.
        telefono (str): Teléfono del estudiante.

    Returns:
        Estudiante: El estudiante creado.
    """
    estudiante = Estudiante(nombre=nombre, correo=correo, telefono=telefono)
    sesion.add(estudiante)
    sesion.commit()
    sesion.refresh(estudiante)
    return estudiante

def obtener_estudiante(sesion: Session, id_estudiante: int):
    """
    Obtiene un estudiante por su ID.

    Args:
        sesion (Session): Sesión de la base de datos.
        id_estudiante (int): ID del estudiante.

    Returns:
        Estudiante: El estudiante encontrado.
    """
    return sesion.get(Estudiante, id_estudiante)