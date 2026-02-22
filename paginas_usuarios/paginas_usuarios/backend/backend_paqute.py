
# from datetime import datetime, timedelta
# from .conexion import engine
# #import openai
# import reflex as rx
# #from sqlmodel import asc, desc, func, or_, select
# from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
# from ..models.modelos_db import Paquete


# class PaqueteState(rx.State):

#     paquete_actual: Paquete = Paquete()
#     paquetees: list[Paquete] = []
#     # products: dict[str, str] = {}
#     # email_content_data: str = (
#     #     "Click 'Generate Email' to generate a personalized sales email."
#     # )
#     # gen_response = False
#     # tone: str = "😊 Formal"
#     length: int = 1000
#     search_value: str = ""
#     sort_value: str = ""
#     sort_reverse: bool = False
    
#     LISTA_NIVELES = {
#         'Basico', 'Medio', 'Avanzado'
#     }
#     titulo:str=""
#     nivel:str="Medio"
#     descripcion:str=""

#     nombre_archivo_logo:str=""
#     nombre_archivo_img_portada:str=""
#     nombre_archivo_contenido:str=""
#     nombre_archivo_video_corto:str=""
    
#     @rx.event
#     def set_length(self, value: list[int | float]):
#         self.length = int(value[0])

#     def load_entries(self) -> list[Paquete]:
#         """Get all Paquetes from the database."""
#         with Session(engine) as sesion:
#             query = select(Paquete)
#             if self.search_value:
#                 search_value = f"%{str(self.search_value).lower()}%"
#                 # query = query.where(
#                 #     or_(
#                 #         *[
#                 #             getattr(Paquete, field).ilike(search_value)
#                 #             for field in Paquete.get_fields()
#                 #         ],
#                 #     )
#                 # )
#                 query = query.where(
#                         or_(
#                             Paquete.titulo.ilike(search_value),
#                             Paquete.nivel.ilike(search_value),
#                             Paquete.descripcion.ilike(search_value),
                            
#                         )
#                     )

#             if self.sort_value:
#                 sort_column = getattr(Paquete, self.sort_value)
#                 # if self.sort_value == "monto":
#                 #     order = desc(sort_column) if self.sort_reverse else asc(sort_column)
#                 # else:
#                 order = (
#                         desc(func.lower(sort_column))
#                         if self.sort_reverse
#                         else asc(func.lower(sort_column))
#                     )
#                 query = query.order_by(order)

#             self.paquetees = sesion.exec(query).all()

#     def sort_values(self, sort_value: str):
#         self.sort_value = sort_value
#         self.load_entries()

#     def toggle_sort(self):
#         self.sort_reverse = not self.sort_reverse
#         self.load_entries()

#     def filter_values(self, search_value):
#         self.search_value = search_value
#         self.load_entries()

#     def get_paquete(self, paquete_: Paquete):
#         self.paquete_actual = paquete_

#     def add_paquete_to_db(self):
#         print("                add_paquete_to_db  ")
#         print(f"titulo : {self.titulo}")
#         print(f"nivel :  {self.nivel}")
#         print(f"descripcion: {self.descripcion}")
#         # print(form_data)
#         # self.paquete_actual = Paquete(**form_data)
#         # # self.costo_actual.monto=int(form_data["monto"])
#         # # self.costo_actual.moneda=form_data["moneda"]
#         # # self.costo_actual.descripcion=form_data["descripcion"]
#         # with Session(engine) as sesion:
#         #     if sesion.exec(
#         #         select(Paquete).where(and_(Paquete.titulo == self.paquete_actual.titulo,Paquete.nivel == self.paquete_actual.nivel))
#         #     ).first():
#         #         return rx.window_alert("El y el nivel del Paquete ya existe")
#         #     sesion.add(self.paquete_actual)
#         #     sesion.commit()
#         #     sesion.refresh(self.paquete_actual)
#         # self.load_entries()
#         # return rx.toast.info(
#         #     f"Paquete {self.paquete_actual.titulo} {self.paquete_actual.nivel} se ha adicionado.",
#         #     position="bottom-right",
#         # )

#     def update_paquete_to_db(self, form_data: dict):
#         # print("   lllllllllllllllll             update_costo_to_db  ")
#         # print(form_data)
#         with Session(engine) as sesion:
#             paquete_ = sesion.exec(
#                 select(Paquete).where(Paquete.id == self.paquete_actual.id)
#             ).first()
#             paquete_.set(**form_data)
#             # Paquete_.monto=int(form_data["monto"])
#             # Paquete_.moneda=form_data["moneda"]
#             # Paquete_.descripcion=form_data["descripcion"]
#             sesion.add(paquete_)
#             sesion.commit()
#             sesion.refresh(paquete_)
#             self.paquete_actual = paquete_
#         self.load_entries()
#         return rx.toast.info(
#             f"Paquete {self.paquete_actual.titulo} {self.paquete_actual.nivel} se ha actualizado.",
#             position="bottom-right",
#         )


#     def delete_paquete(self, paquete_eliminar: Paquete):
#         """Delete a customer from the database."""
#         with Session(engine) as sesion:
#             _paquete_ = sesion.exec(select(Paquete).where(Paquete.id == paquete_eliminar.id)).first()
#             sesion.delete(_paquete_)
#             sesion.commit()
#         self.load_entries()
#         return rx.toast.info(
#             f"Paquete {self.paquete_actual.titulo} {self.paquete_actual.nivel} se ha Eliminado.",
#         )