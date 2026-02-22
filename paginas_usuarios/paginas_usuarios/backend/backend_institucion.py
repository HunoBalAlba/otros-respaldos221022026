
from datetime import datetime, timedelta
from .conexion import engine
#import openai
import reflex as rx
#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
from ..models.modelos_db import Institucion


class InstitucionState(rx.State):

    institucion_actual: Institucion = Institucion()
    instituciones: list[Institucion] = []
    # products: dict[str, str] = {}
    # email_content_data: str = (
    #     "Click 'Generate Email' to generate a personalized sales email."
    # )
    # gen_response = False
    # tone: str = "😊 Formal"
    length: int = 1000
    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    @rx.event
    def set_length(self, value: list[int | float]):
        self.length = int(value[0])

    def load_entries(self) -> list[Institucion]:
        """Get all Institucions from the database."""
        with Session(engine) as sesion:
            query = select(Institucion)
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"
                # query = query.where(
                #     or_(
                #         *[
                #             getattr(Institucion, field).ilike(search_value)
                #             for field in Institucion.get_fields()
                #         ],
                #     )
                # )
                query = query.where(
                        or_(
                            Institucion.universidad.ilike(search_value),
                            Institucion.facultad.ilike(search_value),
                            Institucion.carrera.ilike(search_value),

                            Institucion.facultad.ilike(search_value),
                            Institucion.universidad.ilike(search_value),
                            Institucion.facultad.ilike(search_value),

                            Institucion.nombre_institucion.ilike(search_value),
                            Institucion.sigla_institucion.ilike(search_value),
                            Institucion.direccion.ilike(search_value),

                            Institucion.celular.ilike(search_value),
                            Institucion.sigla_institucion.ilike(search_value),
                            Institucion.detalle.ilike(search_value),
                            
                        )
                    )

            if self.sort_value:
                sort_column = getattr(Institucion, self.sort_value)
                # if self.sort_value == "monto":
                #     order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                # else:
                order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)

            self.instituciones = sesion.exec(query).all()

    def sort_values(self, sort_value: str):
        self.sort_value = sort_value
        self.load_entries()

    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries()

    def filter_values(self, search_value):
        self.search_value = search_value
        self.load_entries()

    def get_institucion(self, institucion_: Institucion):
        self.institucion_actual = institucion_

    def add_institucion_to_db(self, form_data: dict):
        # print("                add_costo_to_db  ")
        # print(form_data)
        self.institucion_actual = Institucion(**form_data)
        # self.costo_actual.monto=int(form_data["monto"])
        # self.costo_actual.moneda=form_data["moneda"]
        # self.costo_actual.descripcion=form_data["descripcion"]
        with Session(engine) as sesion:
            if sesion.exec(
                select(Institucion).where(and_(Institucion.nombre_institucion == self.institucion_actual.nombre_institucion,Institucion.sigla_institucion == self.institucion_actual.sigla_institucion))
            ).first():
                return rx.window_alert("El Nombre y la sigla de la institucion ya existe")
            sesion.add(self.institucion_actual)
            sesion.commit()
            sesion.refresh(self.institucion_actual)
        self.load_entries()
        return rx.toast.info(
            f"Institucion {self.institucion_actual.nombre_institucion} {self.institucion_actual.sigla_institucion} se ha adicionado.",
            position="bottom-right",
        )

    def update_institucion_to_db(self, form_data: dict):
        # print("   lllllllllllllllll             update_costo_to_db  ")
        # print(form_data)
        with Session(engine) as sesion:
            institucion_ = sesion.exec(
                select(Institucion).where(Institucion.id == self.institucion_actual.id)
            ).first()
            institucion_.set(**form_data)
            # institucion_.monto=int(form_data["monto"])
            # institucion_.moneda=form_data["moneda"]
            # institucion_.descripcion=form_data["descripcion"]
            sesion.add(institucion_)
            sesion.commit()
            sesion.refresh(institucion_)
            self.institucion_actual = institucion_
        self.load_entries()
        return rx.toast.info(
            f"Institucion {self.institucion_actual.nombre_institucion} {self.institucion_actual.sigla_institucion} se ha actualizado.",
            position="bottom-right",
        )


    def delete_institucion(self, institucion_eliminar: Institucion):
        """Delete a customer from the database."""
        with Session(engine) as sesion:
            _institucion_ = sesion.exec(select(Institucion).where(Institucion.id == institucion_eliminar.id)).first()
            sesion.delete(_institucion_)
            sesion.commit()
        self.load_entries()
        return rx.toast.info(
            f"Institucion {self.institucion_actual.nombre_institucion} {self.institucion_actual.sigla_institucion} se ha Eliminado.",
        )