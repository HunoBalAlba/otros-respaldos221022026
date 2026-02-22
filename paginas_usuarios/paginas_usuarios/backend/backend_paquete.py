from typing import Dict, List

#import numpy as np
#import pandas as pd
import reflex as rx
from datetime import datetime, timedelta
from .conexion import engine
#import openai
from uuid import UUID, uuid4

#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
from ..models.modelos_db import Paquete,Archivo,PaqueteTieneArchivo
from ..models.modelos_join import PaqueteArchivo


nba_csv = "nbastats.csv"


class PaqueteState(rx.State):
    """The app state."""

    paquete_actual: PaqueteArchivo = PaqueteArchivo()
    paquetes: list[PaqueteArchivo] = []

    #paquetes_y_sus_archivos: Dict[str, Dict] = {}

    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    total_items: int = 0
    offset: int = 0
    limit: int = 12  # Number of rows per page
    ####################################### 

    LISTA_NIVELES = {
        'Basico', 'Medio', 'Avanzado'
    }
    titulo:str=""
    nivel:str="Medio"
    descripcion:str=""

    titulo_original:str=""
    nivel_original:str=""
    descripcion_original:str=""

    archivo_logo_original:Archivo = Archivo()
    archivo_img_portada_original:Archivo = Archivo()
    archivo_contenido_original:Archivo = Archivo()
    archivo_video_corto_original:Archivo = Archivo()

    archivo_logo_actual:Archivo = Archivo()
    archivo_img_portada_actual:Archivo = Archivo()
    archivo_contenido_actual:Archivo = Archivo()
    archivo_video_corto_actual:Archivo = Archivo()



    @rx.var(cache=True)
    def filtered_sorted_paquetes(self) -> list[PaqueteArchivo]:
        paquetes = self.paquetes

        # # Filter paquetes based on selected item
        # if self.sort_value:
        #     if self.sort_value in ["tamano_bytes"]:
        #         paquetes = sorted(
        #             paquetes,
        #             key=lambda Paquete: float(getattr(Paquete, self.sort_value)),
        #             reverse=self.sort_reverse,
        #         )
        #     else:
        #         paquetes = sorted(
        #             paquetes,
        #             key=lambda Paquete: str(getattr(Paquete, self.sort_value)).lower(),
        #             reverse=self.sort_reverse,
        #         )

        # # Filter paquetes based on search value
        # if self.search_value:
        #     search_value = self.search_value.lower()
        #     paquetes = [
        #         Paquete
        #         for Paquete in paquetes
        #         if any(
        #             search_value in str(getattr(Paquete, attr)).lower()
        #             for attr in [
        #                 "nombre",
        #                 "extension",
                        
        #             ]
        #         )
        #     ]

        return paquetes

    @rx.var(cache=True)
    def page_number(self) -> int:
        return (self.offset // self.limit) + 1

    @rx.var(cache=True)
    def total_pages(self) -> int:
        return (self.total_items // self.limit) + (
            1 if self.total_items % self.limit else 0
        )

    @rx.var(cache=True, initial_value=[])
    def get_current_page(self) -> list[PaqueteArchivo]:
        start_index = self.offset
        end_index = start_index + self.limit
        return self.filtered_sorted_paquetes[start_index:end_index]

    def prev_page(self):
        if self.page_number > 1:
            self.offset -= self.limit

    def next_page(self):
        if self.page_number < self.total_pages:
            self.offset += self.limit

    def first_page(self):
        self.offset = 0

    def last_page(self):
        self.offset = (self.total_pages - 1) * self.limit

    def load_entries(self) -> list[PaqueteArchivo]:
        """Get all Paquetes from the database."""
        with Session(engine) as sesion:
            
            query = select(Paquete).where(Paquete.esta_eliminado==False)
            
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"

                query = query.where(
                        or_(
                            Paquete.titulo.ilike(search_value),
                            Paquete.nivel.ilike(search_value),
                            Paquete.descripcion.ilike(search_value),
                        )
                    )

            if self.sort_value:
                sort_column = getattr(Paquete, self.sort_value)
                #print("sort_column:: ",sort_column)
                if self.sort_value == "fecha_hora_registro":
                    order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                else:
                    order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)
            else:
                order = desc(Paquete.fecha_hora_registro) 
                query = query.order_by(order)

            paquetes_solo = sesion.exec(query).all()
            
            paquetes_todos_los_archivos = sesion.exec(select(Paquete,PaqueteTieneArchivo,Archivo).where(and_(
                PaqueteTieneArchivo.paquete_id==Paquete.id,
                PaqueteTieneArchivo.archivo_id==Archivo.id,
                PaqueteTieneArchivo.esta_eliminado==False,
                Paquete.esta_eliminado==False))).all()

            self.paquetes.clear()

            for PP_a in paquetes_solo:           
                obj_paquete_archivo=PaqueteArchivo(
                        id=PP_a.id,######
                        titulo=PP_a.titulo,
                        nivel=PP_a.nivel,
                        descripcion=PP_a.descripcion,
                    )
                bandera=False
                for PP,PPTTAA,AA in paquetes_todos_los_archivos:
                    if PP_a.id==PP.id:
                        bandera=True
                        if PPTTAA.tipo_uso_archivo=="logo":
                            obj_paquete_archivo.paquete_archivo_id_logo_id=PPTTAA.id
                            obj_paquete_archivo.nombre_archivo_logo=f"{AA.nombre}.{AA.extension}"
                        if PPTTAA.tipo_uso_archivo=="video":
                            obj_paquete_archivo.paquete_archivo_id_video_id=PPTTAA.id
                            obj_paquete_archivo.nombre_archivo_video=f"{AA.nombre}.{AA.extension}"
                        if PPTTAA.tipo_uso_archivo=="portada":
                            obj_paquete_archivo.paquete_archivo_id_portada_id=PPTTAA.id
                            obj_paquete_archivo.nombre_archivo_img_portada=f"{AA.nombre}.{AA.extension}"
                        if PPTTAA.tipo_uso_archivo=="contenido":
                            obj_paquete_archivo.paquete_archivo_id_contenido_id=PPTTAA.id
                            obj_paquete_archivo.nombre_archivo_contenido=f"{AA.nombre}.{AA.extension}"
                        
                    #print(str(obj_paquete_archivo.id))
                #id_str=str(obj_paquete_archivo.id)
                if bandera:
                    self.paquetes.append(obj_paquete_archivo)

            self.total_items = len(self.paquetes)


    def filter_borrar_busqueda(self):
        self.setvar("search_value", ""),
        self.load_entries()

    def sort_values(self, sort_value: str):
        self.sort_value = sort_value
        self.load_entries()
    
    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries()

    def filter_values(self, search_value):
        self.search_value = search_value
        self.load_entries()


    @rx.var
    def titulo_is_empty(self)->bool:
        return not (self.titulo and self.titulo.strip())
    @rx.var
    def validar_cambios_atributos(self)->bool:
        return(
              self.titulo_is_empty
        )
    
    def get_paquete(self, paquete_t: PaqueteArchivo):
        self.vaciar_listas_de_archivos_elegidos()
        self.vaciar_listas_de_archivos_originales()
        self.paquete_actual = paquete_t

        self.titulo_original=paquete_t.titulo
        self.nivel_original=paquete_t.nivel
        self.descripcion_original=paquete_t.descripcion

        self.titulo=paquete_t.titulo
        self.nivel=paquete_t.nivel
        self.descripcion=paquete_t.descripcion
        
        with Session(engine) as sesion:
            query = select(Paquete,PaqueteTieneArchivo,Archivo).where(and_(
                PaqueteTieneArchivo.paquete_id==Paquete.id,
                PaqueteTieneArchivo.archivo_id==Archivo.id,
                PaqueteTieneArchivo.esta_eliminado==False,
                Paquete.id==paquete_t.id))
            paquetes_ppttaa = sesion.exec(query).all()
            for PP,PPTTAA,AA in paquetes_ppttaa:
                    if paquete_t.id==PP.id:
                        if PPTTAA.tipo_uso_archivo=="logo":
                            self.archivo_logo_original=AA
                            self.set_archivo_logo_actual(AA)
                        if PPTTAA.tipo_uso_archivo=="portada":
                            self.archivo_img_portada_original=AA
                            self.set_archivo_imagen_portada_actual(AA)
                        if PPTTAA.tipo_uso_archivo=="video":
                            self.archivo_video_corto_original=AA
                            self.set_archivo_video_actual(AA)
                        if PPTTAA.tipo_uso_archivo=="contenido":
                            self.archivo_contenido_original=AA
                            self.set_archivo_contenido_actual(AA)
                       
        # print(f"archivo_logo_actual : {self.archivo_logo_actual}")
        # print(f"archivo_img_portada_actual : {self.archivo_img_portada_actual}")
        # print(f"archivo_video_corto_actual : {self.archivo_video_corto_actual}")
        # print(f"archivo_contenido_actual : {self.archivo_contenido_actual}")

        

    def set_archivo_logo_actual(self, archivo_: Archivo):
        archivo_.es_elegido=True      
        self.archivo_logo_actual = archivo_
        #print(str(self.archivo_logo_actual))

    def set_archivo_imagen_portada_actual(self,archivo_: Archivo):
        archivo_.es_elegido=True
        self.archivo_img_portada_actual = archivo_
        #print(str(self.archivo_img_portada_actual))

    def set_archivo_video_actual(self, archivo_: Archivo):
        archivo_.es_elegido=True
        self.archivo_video_corto_actual = archivo_
        #print(str(self.archivo_video_corto_actual))

    def set_archivo_contenido_actual(self, archivo_: Archivo):
        archivo_.es_elegido=True
        self.archivo_contenido_actual = archivo_
        #print(str(self.archivo_contenido_actual))
    
    #########################################################################3

    def add_paquete_to_db(self):
        # print("                add_paquete_to_db  ")
        # print(f"titulo : {self.titulo}")
        # print(f"nivel :  {self.nivel}")
        # print(f"descripcion: {self.descripcion}")

        # print(f"contenido :: {str(self.archivo_contenido_actual)}")
        # print(f"video :: {str(self.archivo_video_corto_actual)}")
        # print(f"portada :: {str(self.archivo_img_portada_actual)}")
        # print(f"logo :: {str(self.archivo_logo_actual)}")
        #async with self:
        fecha_de_registro=datetime.now()
        paquete_nuevo = Paquete(
            titulo=self.titulo,
            nivel=self.nivel,
            descripcion=self.descripcion,

            esta_eliminado=False,
            fecha_hora_registro=fecha_de_registro,
            esta_modificado=False,
            #registrador_id=

        )

        with Session(engine) as sesion:
            if sesion.exec(
                select(Paquete).where(and_(Paquete.titulo == paquete_nuevo.titulo,
                                           Paquete.nivel == paquete_nuevo.nivel,
                                           Paquete.esta_eliminado==False))
            ).first():
                return rx.toast.warning("El y el nivel del Paquete ya existe")
            sesion.add(paquete_nuevo)
            sesion.commit()
            sesion.refresh(paquete_nuevo)
            
            ultimo_paquete=sesion.exec(
                select(Paquete).where(and_(Paquete.titulo == paquete_nuevo.titulo,
                                           Paquete.nivel == paquete_nuevo.nivel,
                                           Paquete.esta_eliminado==False))
            ).first()
            if self.archivo_logo_actual.es_elegido:
                nuevo_registro=PaqueteTieneArchivo(
                    tipo_uso_archivo="logo",
                    fecha_registro=fecha_de_registro,
                    paquete_id=ultimo_paquete.id,
                    archivo_id=self.archivo_logo_actual.id,  
                )
                sesion.add(nuevo_registro)
                sesion.commit()
            if self.archivo_img_portada_actual.es_elegido:
                nuevo_registro_portada=PaqueteTieneArchivo(
                    tipo_uso_archivo="portada",
                    fecha_registro=fecha_de_registro,
                    paquete_id=ultimo_paquete.id,
                    archivo_id= self.archivo_img_portada_actual.id,  
                )
                sesion.add(nuevo_registro_portada)
                sesion.commit()
            if self.archivo_video_corto_actual.es_elegido:
                nuevo_registro_video=PaqueteTieneArchivo(
                    tipo_uso_archivo="video",
                    fecha_registro=fecha_de_registro,
                    paquete_id=ultimo_paquete.id,
                    archivo_id=self.archivo_video_corto_actual.id,  
                )
                sesion.add(nuevo_registro_video)
                sesion.commit()
            if self.archivo_contenido_actual.es_elegido:
                nuevo_registro_contenido=PaqueteTieneArchivo(
                    tipo_uso_archivo="contenido",
                    fecha_registro=fecha_de_registro,
                    paquete_id=ultimo_paquete.id,
                    archivo_id=self.archivo_contenido_actual.id,  
                )
                sesion.add(nuevo_registro_contenido)
                sesion.commit()
            #sesion.refresh(ultimo_paquete)
        
        self.load_entries()
        return rx.toast.info(
            f"Paquete {self.paquete_actual.titulo} {self.paquete_actual.nivel} se ha adicionado.",
            position="bottom-right",
        ) 
    def vaciar_listas_de_archivos_elegidos(self):
        self.archivo_contenido_actual=Archivo()
        self.archivo_video_corto_actual=Archivo()
        self.archivo_img_portada_actual=Archivo()
        self.archivo_logo_actual=Archivo()

    def vaciar_listas_de_archivos_originales(self):
        self.archivo_contenido_original=Archivo()
        self.archivo_video_corto_original=Archivo()
        self.archivo_img_portada_original=Archivo()
        self.archivo_logo_original=Archivo()

    def update_paquete_to_db(self):
        
        # print("   lllllllllllllllll             update_paquete_to_db  ")
        # print(f"titulo : {self.paquete_actual.titulo}")
        # print(f"nivel :  {self.paquete_actual.nivel}")
        # print(f"descripcion: {self.paquete_actual.descripcion}")

        # print(f"contenido :: {str(self.archivo_contenido_actual)}")
        # print(f"video :: {str(self.archivo_video_corto_actual)}")
        # print(f"portada :: {str(self.archivo_img_portada_actual)}")
        # print(f"logo :: {str(self.archivo_logo_actual)}")
        fecha_de_registro=datetime.now()

        with Session(engine) as sesion:
            if self.titulo!=self.titulo_original or self.nivel!=self.nivel_original or self.descripcion!=self.descripcion_original:
                paquete_ = sesion.exec(
                    select(Paquete).where(Paquete.id == self.paquete_actual.id)
                ).first()

                #creamos una copia
                paquete_copia=Paquete(
                    titulo=paquete_.titulo,
                    nivel=paquete_.nivel,
                    descripcion=paquete_.descripcion,

                    esta_eliminado=True,
                    fecha_hora_registro=fecha_de_registro,
                    esta_modificado=paquete_.esta_modificado,
                    #registrador_id=
                    registro_id=paquete_.id
                )
                sesion.add(paquete_copia)

                #modificacmos el registro
                paquete_.titulo=self.titulo
                paquete_.nivel=self.nivel
                paquete_.descripcion=self.descripcion

                paquete_.esta_eliminado=False
                paquete_.fecha_hora_registro=fecha_de_registro
                paquete_.esta_modificado=True
                #paquete_.registrador_id=

                sesion.add(paquete_)
                sesion.commit()
                sesion.refresh(paquete_)
            #self.paquete_actual = paquete_
            #####################################3
            

            if self.archivo_logo_actual.id!=self.archivo_logo_original.id and self.archivo_logo_actual.es_elegido:
                
                paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == self.paquete_actual.paquete_archivo_id_logo_id)
                ).first()
                #print(f"ver consulta: {paquete_tiene_archivo}  es elegido: {self.archivo_logo_actual.es_elegido}")
                if paquete_tiene_archivo is None :
                    #creamos un nuevo registro
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo="logo",
                        fecha_registro=fecha_de_registro,
                        paquete_id=self.paquete_actual.id,
                        archivo_id=self.archivo_logo_actual.id,
                        #registrador_id=
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                else:  
                    #creamos una copia del paqueteTieneArchivo original
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo=paquete_tiene_archivo.tipo_uso_archivo,
                        fecha_registro=paquete_tiene_archivo.fecha_registro,
                        paquete_id=paquete_tiene_archivo.paquete_id,
                        archivo_id=paquete_tiene_archivo.archivo_id,
                        esta_eliminado=True,
                        esta_modificado=paquete_tiene_archivo.esta_modificado,
                        #registrador_id=
                        registro_id=  paquete_tiene_archivo.id
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                    #seleccionamos el registro paquete_tiene_archivo
                    paquete_tiene_archivo.archivo_id=self.archivo_logo_actual.id
                    paquete_tiene_archivo.paquete_id=self.paquete_actual.id
                    paquete_tiene_archivo.fecha_registro=fecha_de_registro
                    paquete_tiene_archivo.tipo_uso_archivo="logo"
                    paquete_tiene_archivo.esta_eliminado=False
                    paquete_tiene_archivo.esta_modificado=True
                    #paquete_tiene_archivo.registrador_id=
                    sesion.add(paquete_tiene_archivo)
                    sesion.commit()
                    sesion.refresh(paquete_tiene_archivo)
            #########     verificar cambios en imagen de  portada
            if self.archivo_img_portada_actual.id!=self.archivo_img_portada_original.id and self.archivo_img_portada_actual.es_elegido:
                
                paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == self.paquete_actual.paquete_archivo_id_portada_id)
                ).first()
                #print(f"\n\n\n ver consulta: {paquete_tiene_archivo} es elegido: {self.archivo_img_portada_actual.es_elegido}")
                if paquete_tiene_archivo is None :
                    #creamos un nuevo registro
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo="portada",
                        fecha_registro=fecha_de_registro,
                        paquete_id=self.paquete_actual.id,
                        archivo_id=self.archivo_img_portada_actual.id,
                        #registrador_id=
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                else:  
                    #creamos una copia del paqueteTieneArchivo original
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo=paquete_tiene_archivo.tipo_uso_archivo,
                        fecha_registro=paquete_tiene_archivo.fecha_registro,
                        paquete_id=paquete_tiene_archivo.paquete_id,
                        archivo_id=paquete_tiene_archivo.archivo_id,
                        esta_eliminado=True,
                        esta_modificado=paquete_tiene_archivo.esta_modificado,
                        #registrador_id=
                        registro_id=  paquete_tiene_archivo.id
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                    #seleccionamos el registro paquete_tiene_archivo
                    paquete_tiene_archivo.archivo_id=self.archivo_img_portada_actual.id
                    paquete_tiene_archivo.paquete_id=self.paquete_actual.id
                    paquete_tiene_archivo.fecha_registro=fecha_de_registro
                    paquete_tiene_archivo.tipo_uso_archivo="portada"
                    paquete_tiene_archivo.esta_eliminado=False
                    paquete_tiene_archivo.esta_modificado=True
                    #paquete_tiene_archivo.registrador_id=
                    sesion.add(paquete_tiene_archivo)
                    sesion.commit()
                    sesion.refresh(paquete_tiene_archivo)
            ######### verificamos cambios en el archivvo contenido
            if self.archivo_contenido_actual.id!=self.archivo_contenido_original.id and self.archivo_contenido_actual.es_elegido:
                
                paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == self.paquete_actual.paquete_archivo_id_contenido_id)
                ).first()
                # print(f"\n\n\n ver consulta: {paquete_tiene_archivo} es elegido : {self.archivo_contenido_actual.es_elegido}")
                # print(f"\n\n archivo_contenido_actual{self.archivo_contenido_actual} ")
                # print(f"\n\n archivo_contenido_original{self.archivo_contenido_original} ")

                if paquete_tiene_archivo is None :
                    #creamos un nuevo registro
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo="contenido",
                        fecha_registro=fecha_de_registro,
                        paquete_id=self.paquete_actual.id,
                        archivo_id=self.archivo_contenido_actual.id,
                        #registrador_id=
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                else:  
                    #creamos una copia del paqueteTieneArchivo original
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo=paquete_tiene_archivo.tipo_uso_archivo,
                        fecha_registro=paquete_tiene_archivo.fecha_registro,
                        paquete_id=paquete_tiene_archivo.paquete_id,
                        archivo_id=paquete_tiene_archivo.archivo_id,
                        esta_eliminado=True,
                        esta_modificado=paquete_tiene_archivo.esta_modificado,
                        #registrador_id=
                        registro_id=  paquete_tiene_archivo.id
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                    #seleccionamos el registro paquete_tiene_archivo
                    paquete_tiene_archivo.archivo_id=self.archivo_contenido_actual.id
                    paquete_tiene_archivo.paquete_id=self.paquete_actual.id
                    paquete_tiene_archivo.fecha_registro=fecha_de_registro
                    paquete_tiene_archivo.tipo_uso_archivo="contenido"
                    paquete_tiene_archivo.esta_eliminado=False
                    paquete_tiene_archivo.esta_modificado=True
                    #paquete_tiene_archivo.registrador_id=
                    sesion.add(paquete_tiene_archivo)
                    sesion.commit()
                    sesion.refresh(paquete_tiene_archivo)
            #    verificamos cambios en archivo de video
            if self.archivo_video_corto_actual.id!=self.archivo_video_corto_original.id  and self.archivo_video_corto_actual.es_elegido:
                
                paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == self.paquete_actual.paquete_archivo_id_video_id)
                ).first()
                #print(f"ver consulta: {paquete_tiene_archivo}  es elegido : {self.archivo_video_corto_actual.es_elegido}")
                if paquete_tiene_archivo is None:
                    #creamos un nuevo registro
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo="video",
                        fecha_registro=fecha_de_registro,
                        paquete_id=self.paquete_actual.id,
                        archivo_id=self.archivo_video_corto_actual.id,
                        #registrador_id=
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                else:        
                    #creamos una copia del paqueteTieneArchivo original
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo=paquete_tiene_archivo.tipo_uso_archivo,
                        fecha_registro=paquete_tiene_archivo.fecha_registro,
                        paquete_id=paquete_tiene_archivo.paquete_id,
                        archivo_id=paquete_tiene_archivo.archivo_id,
                        esta_eliminado=True,
                        esta_modificado=paquete_tiene_archivo.esta_modificado,
                        #registrador_id=
                        registro_id=  paquete_tiene_archivo.id
                    )
                    sesion.add(nuevo_registro)
                    sesion.commit()
                    #seleccionamos el registro paquete_tiene_archivo
                    paquete_tiene_archivo.archivo_id=self.archivo_video_corto_actual.id
                    paquete_tiene_archivo.paquete_id=self.paquete_actual.id
                    paquete_tiene_archivo.fecha_registro=fecha_de_registro
                    paquete_tiene_archivo.tipo_uso_archivo="video"
                    paquete_tiene_archivo.esta_eliminado=False
                    paquete_tiene_archivo.esta_modificado=True
                    #paquete_tiene_archivo.registrador_id=
                    sesion.add(paquete_tiene_archivo)
                    sesion.commit()
                    sesion.refresh(paquete_tiene_archivo)
            
        self.load_entries()
        #vaciar_listas_de_archivos_elegidos
        return rx.toast.info(
            f"Paquete {self.paquete_actual.titulo} {self.paquete_actual.nivel} se ha actualizado.",
            position="bottom-right",
        )

    def crear_una_copia_paquete_tiene_archivo_a_eliminar(self, sesion:Session,paquete_tiene_archivo:PaqueteTieneArchivo,fecha_de_registro:datetime):
        #creamos una copia del paqueteTieneArchivo original
                    nuevo_registro=PaqueteTieneArchivo(
                        tipo_uso_archivo=paquete_tiene_archivo.tipo_uso_archivo,
                        fecha_registro=paquete_tiene_archivo.fecha_registro,
                        paquete_id=paquete_tiene_archivo.paquete_id,
                        archivo_id=paquete_tiene_archivo.archivo_id,
                        esta_eliminado=True,
                        esta_modificado=paquete_tiene_archivo.esta_modificado,
                        #registrador_id=
                        registro_id=  paquete_tiene_archivo.id
                    )
                    sesion.add(nuevo_registro)
                    #sesion.commit()
                    #seleccionamos el registro paquete_tiene_archivo

                    paquete_tiene_archivo.fecha_registro=fecha_de_registro
                    paquete_tiene_archivo.esta_eliminado=True
                    paquete_tiene_archivo.esta_modificado=True
                    #paquete_tiene_archivo.registrador_id=
                    sesion.add(paquete_tiene_archivo)
                    sesion.commit()
                    sesion.refresh(paquete_tiene_archivo)

    def delete_paquete(self, paquete_eliminar: PaqueteArchivo):
        """Delete a customer from the database."""
        fecha_de_registro=datetime.now()
        with Session(engine) as sesion:
            _paquete_ = sesion.exec(select(Paquete).where(Paquete.id == paquete_eliminar.id)).first()
                #creamos una copia
            paquete_copia=Paquete(
                    titulo=_paquete_.titulo,
                    nivel=_paquete_.nivel,
                    descripcion=_paquete_.descripcion,

                    esta_eliminado=True,
                    fecha_hora_registro=_paquete_.fecha_hora_registro,
                    esta_modificado=_paquete_.esta_modificado,
                    #registrador_id=
                    registro_id=_paquete_.id
                )
            sesion.add(paquete_copia)
            #sesion.commit()
            #modificacmos el registro
            _paquete_.esta_eliminado=True
            _paquete_.fecha_hora_registro=fecha_de_registro
            _paquete_.esta_modificado=True
            #_paquete_.registrador_id=

            sesion.add(_paquete_)
            sesion.commit()
            sesion.refresh(_paquete_)
            
            paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == paquete_eliminar.paquete_archivo_id_video_id)
                ).first()
            if not(paquete_tiene_archivo is None):
                self.crear_una_copia_paquete_tiene_archivo_a_eliminar(sesion=sesion,paquete_tiene_archivo=paquete_tiene_archivo,fecha_de_registro=fecha_de_registro)
            
            paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == paquete_eliminar.paquete_archivo_id_contenido_id)
                ).first()
            if not(paquete_tiene_archivo is None):
                self.crear_una_copia_paquete_tiene_archivo_a_eliminar(sesion=sesion,paquete_tiene_archivo=paquete_tiene_archivo,fecha_de_registro=fecha_de_registro)
            paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == paquete_eliminar.paquete_archivo_id_portada_id)
                ).first()
            if not(paquete_tiene_archivo is None):
                self.crear_una_copia_paquete_tiene_archivo_a_eliminar(sesion=sesion,paquete_tiene_archivo=paquete_tiene_archivo,fecha_de_registro=fecha_de_registro)
            paquete_tiene_archivo=sesion.exec(
                    select(PaqueteTieneArchivo).where(PaqueteTieneArchivo.id == paquete_eliminar.paquete_archivo_id_logo_id)
                ).first()
            if not(paquete_tiene_archivo is None):
                self.crear_una_copia_paquete_tiene_archivo_a_eliminar(sesion=sesion,paquete_tiene_archivo=paquete_tiene_archivo,fecha_de_registro=fecha_de_registro)
          
            
            # sesion.delete(_paquete_)
            # sesion.commit()
        self.load_entries()
        return rx.toast.info(
            f"Paquete {self.paquete_actual.titulo} {self.paquete_actual.nivel} se ha Eliminado.",
        )
    
    def tiene_extension_video(self,archivo:Paquete)->bool:
        return bool(archivo.extension.lower() in self.EXTENSIONES_VIDEO)
    
    def tiene_extension_imagen(self,archivo:Paquete)->bool:
        return bool(archivo.extension.lower() in self.EXTENSIONES_IMAGEN)
    
    def tiene_extension_pdf(self,archivo:Paquete)->bool:
        return archivo.extension.lower() in self.EXTENSIONES_DOCUMENTO
    
    def _extraer_nombre_y_extension(self, nombre_archivo: str) -> tuple[str, str]:
        """Extrae el nombre base y la extensión de un archivo"""
        partes = nombre_archivo.rsplit('.', 1)  # Dividir por el último punto
        if len(partes) == 1:
            return partes[0], ''  # Caso sin extensión
        return partes[0], partes[1]

    def _archivo_existe_en_db(self, session: Session, nombre: str, extension: str) -> bool:
        """Verifica si un archivo ya existe en la base de datos"""
        return bool(session.exec(
            select(Paquete).where(
                and_(
                    Paquete.nombre == nombre,
                    Paquete.extension == extension.lower()
                )
            )
        ).first())

    def _limpiar_listas_paquetes(self):
        """Limpia todas las listas de paquetes"""
        self.img.clear()
        self.videos.clear()
        self.pdf_s.clear()
        self.otros_paquetes.clear()

    # def update_archivo_to_db(self, form_data: dict):
    #     # print("   lllllllllllllllll             update_costo_to_db  ")
    #     # print(form_data)
    #     pass
    #     # with Session(engine) as sesion:
    #     #     archivo_ = sesion.exec(
    #     #         select(Paquete).where(Paquete.id == self.paquete_actual.id)
    #     #     ).first()
    #     #     print(f"Procesando: {archivo_.nombre}.{archivo_.extension}")
                    
    #     #     #         # Verificar si el archivo ya existe
    #     #     if self._archivo_existe_en_db(sesion, archivo_.nombre, archivo_.extension):
    #     #         yield rx.toast.error(
    #     #             f"El archivo {archivo_.nombre}.{archivo_.extension} ya existe no se pudo editar",
    #     #                     position="bottom-right"
    #     #         )
    #     #         #continue
    #     #     else:
    #     #         #archivo_.set(**form_data)
    #     #         # archivo_.tamano_bytes=int(form_data["tamano_bytes"])
    #     #         # archivo_.ruta=form_data["ruta"]
    #     #         #archivo_.extension=form_data["extension"]
    #     #         archivo_.nombre=form_data["nombre"]
    #     #         #archivo_.grupo_paquete=form_data["grupo_paquete"]
    #     #         sesion.add(archivo_)
    #     #         sesion.commit()
    #     #         sesion.refresh(archivo_)
    #     #         self.paquete_actual = archivo_
    #     # self.load_entries()
    #     # return rx.toast.info(
    #     #     f"Paquete {self.paquete_actual.nombre}.{self.paquete_actual.extension} se ha actualizado.",
    #     #     position="bottom-right",
    #     # )


    # def delete_archivo(self, archivo_eliminar: Paquete):
    #     """Delete a customer from the database."""
    #     with Session(engine) as sesion:
    #         _archivo_ = sesion.exec(select(Paquete).where(Paquete.id == archivo_eliminar.id)).first()
    #         sesion.delete(_archivo_)
    #         sesion.commit()
    #     self.load_entries()
    #     return rx.toast.info(
    #          f"Paquete {archivo_eliminar.nombre}.{archivo_eliminar.extension}  se ha Eliminado.",
    #     )
    # @rx.var(cache=True)
    # def get_age_salary_chart_data(self) -> list[dict]:
    #     age_salary_data = {}
    #     age_count = {}

    #     for Paquete in self.paquetes:
    #         if (
    #             not pd.isna(Paquete.age)
    #             and not pd.isna(Paquete.salary)
    #             and Paquete.team in self.selected_items["teams"]
    #             and Paquete.college in self.selected_items["colleges"]
    #             and Paquete.position in self.selected_items["positions"]
    #             and self.age[0] <= Paquete.age <= self.age[1]
    #             and self.salary[0] <= float(Paquete.salary) <= self.salary[1]
    #         ):
    #             age = Paquete.age
    #             if age not in age_salary_data:
    #                 age_salary_data[age] = 0
    #                 age_count[age] = 0

    #             age_salary_data[age] += float(Paquete.salary)
    #             age_count[age] += 1

    #     return [
    #         {
    #             "age": age,
    #             "average salary": round(
    #                 age_salary_data.get(age, 0) / age_count.get(age, 1), 2
    #             ),
    #         }
    #         for age in range(self.age[0], self.age[1] + 1)  # Ensure we include all ages
    #     ]

    # @rx.var(cache=True)
    # def get_position_salary_chart_data(self) -> list[dict]:
    #     position_salary_data = {}
    #     position_count = {}

    #     for Paquete in self.paquetes:
    #         if (
    #             not pd.isna(Paquete.position)
    #             and not pd.isna(Paquete.salary)
    #             and Paquete.team in self.selected_items["teams"]
    #             and Paquete.college in self.selected_items["colleges"]
    #             and Paquete.position in self.selected_items["positions"]
    #             and self.age[0] <= Paquete.age <= self.age[1]
    #             and self.salary[0] <= float(Paquete.salary) <= self.salary[1]
    #         ):
    #             position = Paquete.position
    #             if position not in position_salary_data:
    #                 position_salary_data[position] = 0
    #                 position_count[position] = 0

    #             position_salary_data[position] += float(Paquete.salary)
    #             position_count[position] += 1

    #     return [
    #         {
    #             "position": position,
    #             "average salary": round(
    #                 position_salary_data[position] / position_count[position], 2
    #             ),
    #         }
    #         for position in position_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_team_salary_chart_data(self) -> list[dict]:
    #     team_salary_data = {}
    #     team_count = {}

    #     for Paquete in self.paquetes:
    #         if (
    #             not pd.isna(Paquete.team)
    #             and not pd.isna(Paquete.salary)
    #             and Paquete.team in self.selected_items["teams"]
    #             and Paquete.college in self.selected_items["colleges"]
    #             and Paquete.position in self.selected_items["positions"]
    #             and self.age[0] <= Paquete.age <= self.age[1]
    #             and self.salary[0] <= float(Paquete.salary) <= self.salary[1]
    #         ):
    #             team = Paquete.team
    #             if team not in team_salary_data:
    #                 team_salary_data[team] = 0
    #                 team_count[team] = 0

    #             team_salary_data[team] += float(Paquete.salary)
    #             team_count[team] += 1

    #     return [
    #         {
    #             "team": team,
    #             "average salary": round(team_salary_data[team] / team_count[team], 2),
    #         }
    #         for team in team_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_college_salary_chart_data(self) -> list[dict]:
    #     college_salary_data = {}
    #     college_count = {}

    #     for Paquete in self.paquetes:
    #         if (
    #             not pd.isna(Paquete.college)
    #             and not pd.isna(Paquete.salary)
    #             and Paquete.team in self.selected_items["teams"]
    #             and Paquete.college in self.selected_items["colleges"]
    #             and Paquete.position in self.selected_items["positions"]
    #             and self.age[0] <= Paquete.age <= self.age[1]
    #             and self.salary[0] <= float(Paquete.salary) <= self.salary[1]
    #         ):
    #             college = Paquete.college
    #             if college not in college_salary_data:
    #                 college_salary_data[college] = 0
    #                 college_count[college] = 0

    #             college_salary_data[college] += float(Paquete.salary)
    #             college_count[college] += 1

    #     return [
    #         {
    #             "college": college,
    #             "average salary": round(
    #                 college_salary_data[college] / college_count[college], 2
    #             ),
    #         }
    #         for college in college_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_team_age_average_data(self) -> list[dict]:
    #     team_age_data = {}
    #     team_count = {}

    #     for Paquete in self.paquetes:
    #         if (
    #             not pd.isna(Paquete.team)
    #             and not pd.isna(Paquete.age)
    #             and Paquete.team in self.selected_items["teams"]
    #             and Paquete.college in self.selected_items["colleges"]
    #             and Paquete.position in self.selected_items["positions"]
    #             and self.age[0] <= Paquete.age <= self.age[1]
    #             and self.salary[0] <= float(Paquete.salary) <= self.salary[1]
    #         ):
    #             team = Paquete.team
    #             if team not in team_age_data:
    #                 team_age_data[team] = []
    #                 team_count[team] = 0

    #             team_age_data[team].append(Paquete.age)
    #             team_count[team] += 1

    #     return [
    #         {
    #             "team": team,
    #             "average age": round(sum(ages) / team_count[team], 2),
    #         }
    #         for team, ages in team_age_data.items()
    #     ]

    # @rx.var(cache=True)
    # def get_position_age_average_data(self) -> list[dict]:
    #     position_age_data = {}
    #     position_count = {}

    #     for Paquete in self.paquetes:
    #         if (
    #             not pd.isna(Paquete.position)
    #             and not pd.isna(Paquete.age)
    #             and Paquete.team in self.selected_items["teams"]
    #             and Paquete.college in self.selected_items["colleges"]
    #             and Paquete.position in self.selected_items["positions"]
    #             and self.age[0] <= Paquete.age <= self.age[1]
    #             and self.salary[0] <= float(Paquete.salary) <= self.salary[1]
    #         ):
    #             position = Paquete.position
    #             if position not in position_age_data:
    #                 position_age_data[position] = []
    #                 position_count[position] = 0

    #             position_age_data[position].append(Paquete.age)
    #             position_count[position] += 1

    #     return [
    #         {
    #             "position": position,
    #             "average age": round(sum(ages) / position_count[position], 2),
    #         }
    #         for position, ages in position_age_data.items()
    #     ]

    # def add_selected(self, list_name: str, item: str):
    #     self.selected_items[list_name].append(item)

    # def remove_selected(self, list_name: str, item: str):
    #     self.selected_items[list_name].remove(item)

    # def add_all_selected(self, list_name: str):
    #     self.selected_items[list_name] = list(all_items[list_name])

    # def clear_selected(self, list_name: str):
    #     self.selected_items[list_name].clear()

    # def random_selected(self, list_name: str):
    #     self.selected_items[list_name] = np.random.choice(
    #         all_items[list_name],
    #         size=np.random.randint(1, len(all_items[list_name]) + 1),
    #         replace=False,
    #     ).tolist()
