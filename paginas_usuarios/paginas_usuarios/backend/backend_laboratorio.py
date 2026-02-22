import os
from ..backend.conexion import engine
#import openai
import reflex as rx
#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
from ..models.modelos_db import Laboratorio,UbicacionGps
from ..models.modelos_join import LaboratorioUbicacionGps

from typing import  Dict
from uuid import UUID, uuid4

class LaboratorioState(rx.State):

    #laboratorio_actual: Laboratorio = Laboratorio()

    laboratorio_ubicacion_actual: LaboratorioUbicacionGps = LaboratorioUbicacionGps()
    laboratorios: list[LaboratorioUbicacionGps] = []
    products: dict[str, str] = {}
    # email_content_data: str = (
    #     "Click 'Generate Email' to generate a personalized sales email."
    # )
    # gen_response = False
    # tone: str = "😊 Formal"
    length: int = 1000
    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    lista_ubicaciones: list[str]=[]
    valor_ubicacion_por_defecto:str=""
    

    @rx.event
    def set_length(self, value: list[int | float]):
        self.length = int(value[0])

    def load_entries(self) -> list[Laboratorio]:

        """Get all laboratorios from the database."""
        with Session(engine) as sesion:
            query_ubicaciones=select(UbicacionGps)
            ubicaciones=sesion.exec(query_ubicaciones).all()
            self.lista_ubicaciones.clear()
            self.valor_ubicacion_por_defecto=""
            for UU in ubicaciones:
                self.lista_ubicaciones.append(UU.descripcion)
            self.valor_ubicacion_por_defecto=self.lista_ubicaciones[0]
            
            # print("...........load_entries..................+++++++++++++++++++++.................")
            # print(f"self.valor_ubicacion_por_defecto:: {self.valor_ubicacion_por_defecto}")
            # #print(f"lista_ubicaaciones_cad :::  {self.lista_ubicaaciones_cad}")
            query = select(Laboratorio,UbicacionGps).where(Laboratorio.ubicacion_gps_id==UbicacionGps.id)
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"
                # query = query.where(
                #     or_(
                #         *[
                #             getattr(Laboratorio, field).ilike(search_value)
                #             for field in Laboratorio.get_fields()
                #         ],
                #     )
                # )
                query = query.where(
                        or_(
                            Laboratorio.nombre.ilike(search_value),
                            cast(Laboratorio.cupo, String).ilike(search_value),
                            Laboratorio.direccion.ilike(search_value),
                        )
                    )

            if self.sort_value:
                sort_column = getattr(Laboratorio, self.sort_value)
                if self.sort_value == "cupo":
                    order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                else:
                    order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)
                #query_ =query.join(UbicacionGps).where(Laboratorio.ubicacion_gps_id==UbicacionGps.id)
            laboratorios_ubicaciones = sesion.exec(query).all()
            # print("  laboratorios_ubicaciones:::  ")
            # print(laboratorios_ubicaciones)
            self.laboratorios.clear()
            for LL,UU in laboratorios_ubicaciones:
                laboratorio_ubicacion_gps=LaboratorioUbicacionGps(
                    id=LL.id,
                    cupo=LL.cupo,
                    nombre=LL.nombre,
                    direccion=LL.direccion,
                    ubicacion_gps_id=LL.ubicacion_gps_id,

                    latitud_ubicacion_gps=UU.latitud,
                    longitud_ubicacion_gps=UU.longitud,
                    fecha_hora_registro_ubicacion_gps=UU.fecha_hora_registro,
                    descripcion_ubicacion_gps=UU.descripcion
                )
                self.laboratorios.append(laboratorio_ubicacion_gps)
            #self.laboratorios = sesion.exec(query).all()

    def sort_values(self, sort_value: str):
        self.sort_value = sort_value
        self.load_entries()

    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries()

    def filter_values(self, search_value):
        self.search_value = search_value
        self.load_entries()

    # #@rx.event   laboratorio_ubicacion_actual
    # def get_laboratorio(self, laboratorio: LaboratorioUbicacionGps):
    #     #default_value="" if (LaboratorioState.lista_ubicaciones_dict is None or laboratorio.ubicacion_gps_id is None) else LaboratorioState.lista_ubicaciones_dict.get(laboratorio.ubicacion_gps_id)
                                
    #     #self.valor_ubicacion_por_defecto= LaboratorioState.lista_ubicaciones_dict.get(laboratorio.descripcion_ubicacion_gps)
    #     #print("valor_ubicacion_por_defecto  :::",self.valor_ubicacion_por_defecto)               
    #     self.laboratorio_actual = laboratorio
    def get_laboratorio_ubicacion(self, laboratorio_ubi: LaboratorioUbicacionGps):              
        self.laboratorio_ubicacion_actual = laboratorio_ubi


    def add_laboratorio_to_db(self, form_data: dict):
   
        laboratorio_nuevo = Laboratorio(
            cupo=int(form_data['cupo']),
            nombre=form_data['nombre'],
            direccion=form_data['direccion'],
        )
        ubicacion_seleccionado=form_data['ubicacion']#.split("|")[0].strip()
        #print(f"ubicacion_seleccionado :{ubicacion_seleccionado}")
        
        with Session(engine) as sesion:
            ubicacion_gps=sesion.exec(
                select(UbicacionGps).where(UbicacionGps.descripcion == ubicacion_seleccionado)
            ).first()
            #print(ubicacion_gps)
            if sesion.exec(
                select(Laboratorio).where(Laboratorio.nombre == laboratorio_nuevo.nombre)
            ).first():
                return rx.window_alert("El laboratorio con este nombre ya existe")
            laboratorio_nuevo.ubicacion_gps_id=ubicacion_gps.id
            ubicacion_gps.esta_usado=True
            sesion.add(ubicacion_gps)
            sesion.add(laboratorio_nuevo)
            sesion.commit()
            sesion.refresh(ubicacion_gps)
            sesion.refresh(laboratorio_nuevo)
        self.load_entries()
        return rx.toast.info(
            f"Laboratorio {laboratorio_nuevo.nombre} se ha adicionado.",
            position="bottom-right",
        )

    def update_laboratorio_to_db(self, form_data: dict):
        print(f"form_data::  {form_data}")
        ubicacion_seleccionado=form_data['ubicacion']#.split("|")[0].strip()
        with Session(engine) as sesion:
            ubicacion_gps=sesion.exec(
                select(UbicacionGps).where(UbicacionGps.descripcion == ubicacion_seleccionado)
            ).first()
            laboratorio = sesion.exec(
                select(Laboratorio).where(Laboratorio.id == self.laboratorio_ubicacion_actual.id)
            ).first()
            print(laboratorio)
            laboratorio.cupo=int(form_data['cupo'])
            laboratorio.nombre=form_data['nombre']
            laboratorio.direccion=form_data['direccion']
            laboratorio.ubicacion_gps_id=ubicacion_gps.id
            ubicacion_gps.esta_usado=True
            sesion.add(ubicacion_gps)
            sesion.add(laboratorio)
            #laboratorio.set(**form_data)
            sesion.commit()
            sesion.refresh(laboratorio)
            #self.laboratorio_actual = laboratorio
        self.load_entries()
        return rx.toast.info(
            f"Laboratorio {form_data['nombre']} se ha modificado.",
            position="bottom-right",
        )

    def delete_laboratorio(self, laboratorio: Laboratorio):
        """Delete a laboratorio_ from the database."""
        with Session(engine) as sesion:
            laboratorio_ = sesion.exec(select(Laboratorio).where(Laboratorio.id == laboratorio.id)).first()
            sesion.delete(laboratorio_)
            sesion.commit()
        self.load_entries()
        return rx.toast.info(
            f"laboratorio {laboratorio.nombre} se ha eliminado.", position="bottom-right"
        )

    # @rx.event(background=True)
    # async def call_openai(self):
    #     session = get_openai_client().chat.completions.create(
    #         user=self.router.session.client_token,
    #         stream=True,
    #         model="gpt-3.5-turbo",
    #         messages=[
    #             {
    #                 "role": "system",
    #                 "content": f"You are a salesperson at Reflex, a company that sells clothing. You have a list of products and customer data. Your task is to write a sales email to a customer recommending one of the products. The email should be personalized and include a recommendation based on the customer's data. The email should be {self.tone} and {self.length} characters long.",
    #             },
    #             {
    #                 "role": "user",
    #                 "content": f"Based on these {products} write a sales email to {self.laboratorio_actual.customer_name} and email {self.laboratorio_actual.email} who is {self.laboratorio_actual.age} years old and a {self.laboratorio_actual.gender} gender. {self.laboratorio_actual.customer_name} lives in {self.laboratorio_actual.location} and works as a {self.laboratorio_actual.job} and earns {self.laboratorio_actual.salary} per year. Make sure the email recommends one product only and is personalized to {self.laboratorio_actual.customer_name}. The company is named Reflex its website is https://reflex.dev.",
    #             },
    #         ],
    #     )
    #     for item in session:
    #         if hasattr(item.choices[0].delta, "content"):
    #             response_text = item.choices[0].delta.content
    #             async with self:
    #                 if response_text is not None:
    #                     self.email_content_data += response_text
    #             yield

    #     async with self:
    #         self.gen_response = False

    # def generate_email(self, user: Customer):
    #     self.laboratorio_actual = user
    #     self.gen_response = True
    #     self.email_content_data = ""
    #     return State.call_openai
