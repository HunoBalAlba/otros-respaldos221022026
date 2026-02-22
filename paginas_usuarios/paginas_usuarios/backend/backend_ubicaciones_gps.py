
from datetime import datetime, timedelta
from ..backend.conexion import engine
#import openai
import reflex as rx
#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
from ..models.modelos_db import UbicacionGps,Laboratorio


class UbicacionGpsState(rx.State):

    ubicacion_actual: UbicacionGps = UbicacionGps()
    ubicaciones: list[UbicacionGps] = []

    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    
    lista_ubicaciones_ocupadas: list[str]=[]

    @rx.event
    def set_length(self, value: list[int | float]):
        self.length = int(value[0])

    def load_entries(self) -> list[UbicacionGps]:
        """Get all ubicaciones from the database."""
        with Session(engine) as sesion:
            lista_ubicaciones_ocupadas=sesion.exec(select(UbicacionGps).join(Laboratorio).where(UbicacionGps.id==Laboratorio.ubicacion_gps_id)).all()
            # print(".................... ")
            # print(self.lista_ubicaciones_ocupadas)
            self.lista_ubicaciones_ocupadas.clear()
            for UU in lista_ubicaciones_ocupadas:
                self.lista_ubicaciones_ocupadas.append(str(UU.id))
            query = select(UbicacionGps)
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"
                # query = query.where(
                #     or_(
                #         *[
                #             getattr(UbicacionGps, field).ilike(search_value)
                #             for field in UbicacionGps.get_fields()
                #         ],
                #     )
                # )
                query = query.where(
                        or_(
                            UbicacionGps.descripcion.ilike(search_value),
                            cast(UbicacionGps.fecha_hora_registro, String).ilike(search_value),
                        )
                    )

            if self.sort_value:
                sort_column = getattr(UbicacionGps, self.sort_value)
                # if self.sort_value == "salary":
                #     #order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                # else:
                if self.sort_value=='fecha_hora_registro':
                    order = (
                        desc(sort_column)
                        if self.sort_reverse
                        else asc(sort_column)
                    )
                else:
                    order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)

            self.ubicaciones = sesion.exec(query).all()

    def sort_values(self, sort_value: str):
        self.sort_value = sort_value
        self.load_entries()

    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries()

    def filter_values(self, search_value):
        self.search_value = search_value
        self.load_entries()

    def get_ubicacion(self, ubicacion_gps: UbicacionGps):
        self.ubicacion_actual = ubicacion_gps

    def add_ubicacion_gps_to_db(self, form_data: dict):
        #print(form_data)
        ubi_gps=form_data['ubi_gps'].split(",")
        latitud=ubi_gps[0]
        longitud=ubi_gps[1]
        if len(ubi_gps)!=2:
            return rx.window_alert("Hubo un error al obtener las coordenadas !")

        nueva_ubicacion_actual = UbicacionGps(
            latitud=latitud,
            longitud=longitud,
            descripcion=form_data["descripcion"]
        )
        #print("form_data++++++++++++++++++++++++++++++++++++")
        with Session(engine) as sesion:
            if sesion.exec(
                select(UbicacionGps).where(UbicacionGps.descripcion == nueva_ubicacion_actual.descripcion)
            ).first():
                return rx.window_alert(f"ubicacion_gps con la descripcion {nueva_ubicacion_actual.descripcion} ya existe!")
            nueva_ubicacion_actual.fecha_hora_registro=datetime.now()
            sesion.add(nueva_ubicacion_actual)
            sesion.commit()
            sesion.refresh(nueva_ubicacion_actual)
        self.load_entries()
        return rx.toast.info(
            f"ubicacion_gps {nueva_ubicacion_actual.descripcion} se ha adicionado.",
            position="bottom-right",
        )

    def update_ubicacion_gps_to_db(self, form_data: dict):
        #print("update_ubicacion_gps_to_db")
        ubi_gps=form_data['ubi_gps'].split(",")
        latitud=ubi_gps[0]
        longitud=ubi_gps[1]
        #print(form_data)
        with Session(engine) as sesion:
            ubicacion_gps = sesion.exec(
                select(UbicacionGps).where(UbicacionGps.id == self.ubicacion_actual.id)
            ).first()
            #ubicacion_gps.set(**form_data)
            #self.ubicacion_actual = UbicacionGps(
            ubicacion_gps.latitud=latitud,
            ubicacion_gps.longitud=longitud,
            ubicacion_gps.descripcion=form_data["descripcion"],
            ubicacion_gps.fecha_hora_registro=datetime.now()
            #)
            sesion.add(ubicacion_gps)
            sesion.commit()
            sesion.refresh(ubicacion_gps)
            self.ubicacion_actual = ubicacion_gps
        self.load_entries()
        return rx.toast.info(
            f"User {self.ubicacion_actual.descripcion} se ha modificado.",
            position="bottom-right",
        )

    def delete_ubicacion_gps(self, ubicacion_gps: UbicacionGps):
        """Delete a customer from the database."""
        with Session(engine) as sesion:
            ubicacion_ = sesion.exec(select(UbicacionGps).where(UbicacionGps.id == ubicacion_gps.id)).first()
            sesion.delete(ubicacion_)
            sesion.commit()
        self.load_entries()
        return rx.toast.info(
            f"ubicacion_gps {ubicacion_gps.descripcion} se ha eliminado.", position="bottom-right"
        )
    
    # def verificar_ubicacion_ocupada(self,ubicacio_gpss:UbicacionGps)->bool:
    #         if str(ubicacio_gpss.id) in self.lista_ubicaciones_ocupadas:
    #             print(" falseeeeee")
    #             return False
    #         else:
    #             print(" true")
    #             return True