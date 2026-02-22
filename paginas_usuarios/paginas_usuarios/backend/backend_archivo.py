
# from datetime import datetime, timedelta
# from .conexion import engine
# #import openai
# import reflex as rx
# #from sqlmodel import asc, desc, func, or_, select
# from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
# from ..models.modelos_db import Archivo


# class ArchivoState(rx.State):

#     archivo_actual: Archivo = Archivo()
#     archivos: list[Archivo] = []

#     length: int = 1000
#     search_value: str = ""
#     sort_value: str = ""
#     sort_reverse: bool = False

#     #########  atributos de archivo
#     grupo_paquete:str=""
    
#     @rx.event
#     def set_length(self, value: list[int | float]):
#         self.length = int(value[0])

#     def load_entries(self) -> list[Archivo]:
#         """Get all Archivo from the database."""
#         with Session(engine) as sesion:
#             query = select(Archivo)
#             if self.search_value:
#                 search_value = f"%{str(self.search_value).lower()}%"

#                 query = query.where(
#                         or_(
#                             Archivo.grupo_paquete.ilike(search_value),
#                             Archivo.nombre.ilike(search_value),
#                             Archivo.extencion.ilike(search_value),

#                             Archivo.ruta.ilike(search_value),
                                                       
#                         )
#                     )

#             if self.sort_value:
#                 sort_column = getattr(Archivo, self.sort_value)
#                 if self.sort_value == "tamano_bytes":
#                     order = desc(sort_column) if self.sort_reverse else asc(sort_column)
#                 else:
#                     order = (
#                         desc(func.lower(sort_column))
#                         if self.sort_reverse
#                         else asc(func.lower(sort_column))
#                     )
#                 query = query.order_by(order)

#             self.archivos = sesion.exec(query).all()

#     def sort_values(self, sort_value: str):
#         self.sort_value = sort_value
#         self.load_entries()

#     def toggle_sort(self):
#         self.sort_reverse = not self.sort_reverse
#         self.load_entries()

#     def filter_values(self, search_value):
#         self.search_value = search_value
#         self.load_entries()

#     def get_archivo(self, archivo_: Archivo):
#         self.archivo_actual = archivo_

#     def add_archivo_to_db(self):
#         print("add_archivo_to_db")
#         pass
#         # # print("                add_costo_to_db  ")
#         # # print(form_data)
#         # #self.archivo_actual = Archivo(**form_data)
#         # self.archivo_actual.tamano_bytes=-1#""#-1 if float(form_data["tamano_bytes"]) is None else float(form_data["tamano_bytes"])
#         # self.archivo_actual.ruta=""#form_data["ruta"]
#         # self.archivo_actual.extencion=""#form_data["extencion"]
#         # self.archivo_actual.nombre=""#form_data["nombre"]
#         # self.archivo_actual.grupo_paquete=form_data["grupo_paquete"]
        
#         # with Session(engine) as sesion:
#         #     if sesion.exec(
#         #         select(Archivo).where(and_(Archivo.nombre == self.archivo_actual.nombre,Archivo.extencion == self.archivo_actual.extencion))
#         #     ).first():
#         #         return rx.window_alert("El Nombre y la extencion  ya existe")
#         #     sesion.add(self.archivo_actual)
#         #     sesion.commit()
#         #     sesion.refresh(self.archivo_actual)
#         # self.load_entries()
#         # return rx.toast.info(
#         #     f"Archivos {self.archivo_actual.nombre}.{self.archivo_actual.extencion} se ha adicionado.",
#         #     position="bottom-right",
#         # )

#     def update_archivo_to_db(self, form_data: dict):
#         # print("   lllllllllllllllll             update_costo_to_db  ")
#         # print(form_data)
#         with Session(engine) as sesion:
#             archivo_ = sesion.exec(
#                 select(Archivo).where(Archivo.id == self.archivo_actual.id)
#             ).first()
#             #archivo_.set(**form_data)
#             archivo_.tamano_bytes=int(form_data["tamano_bytes"])
#             archivo_.ruta=form_data["ruta"]
#             archivo_.extencion=form_data["extencion"]
#             archivo_.nombre=form_data["nombre"]
#             archivo_.grupo_paquete=form_data["grupo_paquete"]
#             sesion.add(archivo_)
#             sesion.commit()
#             sesion.refresh(archivo_)
#             self.archivo_actual = archivo_
#         self.load_entries()
#         return rx.toast.info(
#             f"Archivo {self.archivo_actual.nombre}.{self.archivo_actual.extencion} se ha actualizado.",
#             position="bottom-right",
#         )


#     def delete_archivo(self, archivo_eliminar: Archivo):
#         """Delete a customer from the database."""
#         with Session(engine) as sesion:
#             _archivo_ = sesion.exec(select(Archivo).where(Archivo.id == archivo_eliminar.id)).first()
#             sesion.delete(_archivo_)
#             sesion.commit()
#         self.load_entries()
#         return rx.toast.info(
#              f"Archivo {self.archivo_actual.nombre}.{self.archivo_actual.extencion}  se ha Eliminado.",
#         )