# import reflex as rx
# import uuid
# from sqlmodel import Relationship,Field, create_engine, Session,select

# from datetime import datetime, timedelta

# class Customer(rx.Model, table=True):  # type: ignore
#     """The customer model."""

#     customer_name: str
#     email: str
#     age: int
#     gender: str
#     location: str
#     job: str
#     salary: int


# class UbicacionGps(rx.Model, table=True):
#     __tablename__ = "ubicacion_gps"
#     id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
#     latitud: str
#     longitud: str
#     fecha_hora_registro: datetime
#     descripcion: str

# class Laboratorio(rx.Model, table=True):
#     __tablename__ = "laboratorio"
#     id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
#     cupo: int
#     nombre: str
#     direccion: str
#     ubicacion_gps_id: uuid.UUID = Field(foreign_key="ubicacion_gps.id")
#     #ubicacion_gps: UbicacionGps = Relationship()