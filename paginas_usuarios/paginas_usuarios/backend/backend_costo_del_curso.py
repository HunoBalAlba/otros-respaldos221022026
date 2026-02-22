
from datetime import datetime, timedelta
from .conexion import engine
#import openai
import reflex as rx
#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
from ..models.modelos_db import Costo


class CostoState(rx.State):

    costo_actual: Costo = Costo()
    costos: list[Costo] = []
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

    def load_entries(self) -> list[Costo]:
        """Get all costos from the database."""
        with Session(engine) as sesion:
            query = select(Costo)
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"
                # query = query.where(
                #     or_(
                #         *[
                #             getattr(Costo, field).ilike(search_value)
                #             for field in Costo.get_fields()
                #         ],
                #     )
                # )
                query = query.where(
                        or_(
                            Costo.descripcion.ilike(search_value),
                            Costo.moneda.ilike(search_value),
                            cast(Costo.monto, String).ilike(search_value),
                        )
                    )

            if self.sort_value:
                sort_column = getattr(Costo, self.sort_value)
                if self.sort_value == "monto":
                    order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                else:
                    order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)

            self.costos = sesion.exec(query).all()

    def sort_values(self, sort_value: str):
        self.sort_value = sort_value
        self.load_entries()

    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries()

    def filter_values(self, search_value):
        self.search_value = search_value
        self.load_entries()

    def get_costo(self, costo: Costo):
        self.costo_actual = costo

    def add_costo_to_db(self, form_data: dict):
        # print("                add_costo_to_db  ")
        # print(form_data)
        #self.costo_actual = Costo(**form_data)
        self.costo_actual.monto=int(form_data["monto"])
        self.costo_actual.moneda=form_data["moneda"]
        self.costo_actual.descripcion=form_data["descripcion"]
        with Session(engine) as sesion:
            if sesion.exec(
                select(Costo).where(and_(Costo.monto == self.costo_actual.monto,Costo.moneda == self.costo_actual.moneda))
            ).first():
                return rx.window_alert("Costo con la moneda y el monto ya existe")
            sesion.add(self.costo_actual)
            sesion.commit()
            sesion.refresh(self.costo_actual)
        self.load_entries()
        return rx.toast.info(
            f"Costo {self.costo_actual.monto} {self.costo_actual.moneda} se ha adicionado.",
            position="bottom-right",
        )

    def update_costo_to_db(self, form_data: dict):
        # print("   lllllllllllllllll             update_costo_to_db  ")
        # print(form_data)
        with Session(engine) as sesion:
            costo_ = sesion.exec(
                select(Costo).where(Costo.id == self.costo_actual.id)
            ).first()
            #costo_.set(**form_data)
            costo_.monto=int(form_data["monto"])
            costo_.moneda=form_data["moneda"]
            costo_.descripcion=form_data["descripcion"]
            sesion.add(costo_)
            sesion.commit()
            sesion.refresh(costo_)
            self.costo_actual = costo_
        self.load_entries()
        return rx.toast.info(
            f"Costo {self.costo_actual.monto} {self.costo_actual.moneda} se ha modificado.",
            position="bottom-right",
        )

    # def delete_costo(self, id: int):
    #     """Delete a Costo from the database."""
    #     with Session(engine) as sesion:
    #         costo_ = sesion.exec(select(Costo).where(Costo.id == id)).first()
    #         sesion.delete(costo_)
    #         sesion.commit()
    #     self.load_entries()
    #     return rx.toast.info(
    #         f"Costo {costo_.monto} {costo_.moneda} se ha eliminado.", position="bottom-right"
    #     )
    
    def delete_costo(self, costo_eliminar: Costo):
        """Delete a customer from the database."""
        with Session(engine) as sesion:
            _costo_ = sesion.exec(select(Costo).where(Costo.id == costo_eliminar.id)).first()
            sesion.delete(_costo_)
            sesion.commit()
        self.load_entries()
        return rx.toast.info(
            f"Costo {_costo_.monto} {_costo_.moneda} se ha eliminado.", position="bottom-right"
        )