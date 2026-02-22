from typing import Dict, List

#import numpy as np
#import pandas as pd
import reflex as rx
from datetime import datetime, timedelta,date
from .conexion import engine
#import openai
from uuid import UUID, uuid4

#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
from ..models.modelos_db import CursoPublicado,Usuario,Institucion,Paquete,Costo,Instructor,CursoTieneLaboratorioHorario
#from ..models.modelos_join import CursoPublicado


nba_csv = "nbastats.csv"


class CursoPublicadoState(rx.State):
    """The app state."""
    usuario_autenticado_actual:Usuario=Usuario()
    curso_actual: CursoPublicado = CursoPublicado()
    cursos_publicados: list[CursoPublicado] = []
    #cursos_publicados_y_sus_archivos: Dict[str, Dict] = {}

    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    total_items: int = 0
    offset: int = 0
    limit: int = 12  # Number of rows per page
    ####################################### 
    LISTA_DURACION_UNIDADES = {
        'Sabado(s)','Dia(s)', 'Semana(s)', 'Mes(es)','Semestre(s)','Año(s)'
    }
    duracion_unidades:str="Semana(s)"

    LISTA_DURACION_NUMEROS = {
        '1', '2', '3','4','5','6','7','8','9','10','11'
    }
    duracion_numeros:str="2"
    
    horas_por_dia :str="2"

    LISTA_PARALELO = {
        'A', 'B', 'C','D','E','F'
    }
    paralelo:str="A"

    LISTA_MODALIDAD = {
        'Presencial', 'Semipresencial', 'Virtual'
    }
    modalidad:str="Presencial"
    
    descripcion:str=""

    # fecha_inicio:date=date.today()
    # fecha_conclucion:date=date.today()
    fecha_inicio:str=str(date.today())
    fecha_conclucion:str=str(date.today())

    costo_actual:Costo=Costo()
    institucion_actual: Institucion=Institucion()

    curso_tiene_laboratorio_horario:CursoTieneLaboratorioHorario=CursoTieneLaboratorioHorario()
    instructor_actual:Instructor=Instructor()
    paquete_actual:Paquete=Paquete()

    @rx.event
    def set_duracion_num(self, value: str):
        self.duracion_numeros = value
        self.set_cambios_fecha_inicio_duracion()

    @rx.event
    def set_duracion_uni(self, value: str):
        self.duracion_unidades = value
        self.set_cambios_fecha_inicio_duracion()
    
    @rx.event
    def set_fecha_ini(self, value: str):
        self.fecha_inicio = value
        self.set_cambios_fecha_inicio_duracion()

    #@rx.event
    def set_cambios_fecha_inicio_duracion(self):
        dias=int(self.duracion_numeros)#
        #'Sabado(s)','Dia(s)', 'Semana(s)', 'Mes(es)','Semestre(s)','Año(s)'
        if self.duracion_unidades =='Mes(es)':
            dias=dias*30
        elif self.duracion_unidades =='Semestre(s)':
            dias=dias*30*5
        elif self.duracion_unidades =='Año(s)':
            dias=dias*365
        elif self.duracion_unidades =='Semana(s)':
            dias=dias*7
        if self.duracion_unidades =='Sabado(s)' :
            dias=(dias-1)*7
            diferencia_tiempo = timedelta(days=dias)
        else:
            diferencia_tiempo = timedelta(days=dias-1)
        if self.duracion_unidades =='Sabado(s)':
                self.horas_por_dia="5"
        else:
            self.horas_por_dia="2"
        fecha_obj = datetime.strptime(self.fecha_inicio, "%Y-%m-%d").date()
        #diferencia_tiempo = timedelta(days=dias-1)  # Crea un timedelta de dias días
        nueva_fecha = fecha_obj + diferencia_tiempo
        self.fecha_conclucion=str(nueva_fecha)

    @rx.var(cache=True)
    def filtered_sorted_cursos_publicados(self) -> list[CursoPublicado]:
        cursos_publicados = self.cursos_publicados

        # # Filter cursos_publicados based on selected item
        # if self.sort_value:
        #     if self.sort_value in ["tamano_bytes"]:
        #         cursos_publicados = sorted(
        #             cursos_publicados,
        #             key=lambda CursoPublicado: float(getattr(CursoPublicado, self.sort_value)),
        #             reverse=self.sort_reverse,
        #         )
        #     else:
        #         cursos_publicados = sorted(
        #             cursos_publicados,
        #             key=lambda CursoPublicado: str(getattr(CursoPublicado, self.sort_value)).lower(),
        #             reverse=self.sort_reverse,
        #         )

        # # Filter cursos_publicados based on search value
        # if self.search_value:
        #     search_value = self.search_value.lower()
        #     cursos_publicados = [
        #         CursoPublicado
        #         for CursoPublicado in cursos_publicados
        #         if any(
        #             search_value in str(getattr(CursoPublicado, attr)).lower()
        #             for attr in [
        #                 "nombre",
        #                 "extension",
                        
        #             ]
        #         )
        #     ]

        return cursos_publicados

    @rx.var(cache=True)
    def page_number(self) -> int:
        return (self.offset // self.limit) + 1

    @rx.var(cache=True)
    def total_pages(self) -> int:
        return (self.total_items // self.limit) + (
            1 if self.total_items % self.limit else 0
        )

    @rx.var(cache=True, initial_value=[])
    def get_current_page(self) -> list[CursoPublicado]:
        start_index = self.offset
        end_index = start_index + self.limit
        return self.filtered_sorted_cursos_publicados[start_index:end_index]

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

    def load_entries(self) -> list[CursoPublicado]:
        """Get all CursoPublicados from the database."""
        with Session(engine) as sesion:
            
            #query = select(CursoPublicado).where(CursoPublicado.esta_eliminado==False)
            query = select(CursoPublicado)
            
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"

                query = query.where(
                        or_(
                            CursoPublicado.modalidad.ilike(search_value),
                            CursoPublicado.paralelo.ilike(search_value),
                            CursoPublicado.descripcion.ilike(search_value),
                        )
                    )

            if self.sort_value:
                sort_column = getattr(CursoPublicado, self.sort_value)
                print("sort_column:: ",sort_column)
                # if self.sort_value == "fecha_hora_registro" or self.sort_value=="fecha_inicio" or self.sort_value=="fecha_conclucion":
                #     order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                # else:
                order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)
            # else:
            #     order = desc(CursoPublicado.fecha_hora_registro) 
            #     query = query.order_by(order)

            self.cursos_publicados = sesion.exec(query).all()
            
            self.total_items = len(self.cursos_publicados)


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


    # @rx.var
    # def titulo_is_empty(self)->bool:
    #     return not (self.titulo and self.titulo.strip())
    # @rx.var
    # def validar_cambios_atributos(self)->bool:
    #     return(
    #           self.titulo_is_empty
    #     )
    
    def get_curso_publicado(self, curso_t: CursoPublicado):
        self.curso_actual = curso_t  
    
    def set_instructor_actual(self, instructor_a: Instructor):
        self.instructor_actual = instructor_a
    def set_paquete_actual(self, paquete_a: Paquete):
        self.paquete_actual = paquete_a  
    def set_curso_tiene_horario_laboratorio_actual(self, horario_labo_a: CursoTieneLaboratorioHorario):
        self.curso_tiene_laboratorio_horario = horario_labo_a
    
    def set_costo_actual(self, costo_a: Costo):
        self.costo_actual = costo_a  
    def set_institucion_actual(self, institucion_a: Institucion):
        self.institucion_actual = institucion_a  
    
    #########################################################################3

    def add_curso_to_db(self):
        print("                add_curso_to_db  ")
        print(f"paralelo : {self.paralelo}")
        print(f"fecha_inicio :  {self.fecha_inicio}")
        print(f"duracion:  {self.duracion_numeros} {self.duracion_unidades}")
        print(f"fecha_conlucion: {self.fecha_conclucion}")
        print(f"horas por dia : {self.horas_por_dia}")
        print(f"modalidad :  {self.modalidad}")
        print(f"descripcion: {self.descripcion}")

        curso_publicado_actual = CursoPublicado(
            paralelo=self.paralelo,
            duracion=f"{self.duracion_numeros} {self.duracion_unidades}",
            fecha_inicio=datetime.strptime(self.fecha_inicio, "%Y-%m-%d").date(),
            fecha_conclucion=datetime.strptime(self.fecha_conclucion, "%Y-%m-%d").date(),
            horas_por_dia=self.horas_por_dia,
            modalidad=self.modalidad,
            descripcion=self.descripcion,
            esta_cerrado=False
        )
        # self.costo_actual.monto=int(form_data["monto"])
        # self.costo_actual.moneda=form_data["moneda"]
        # self.costo_actual.descripcion=form_data["descripcion"]
        with Session(engine) as sesion:
            sesion.add(curso_publicado_actual)
            sesion.commit()
            #sesion.refresh(self.institucion_actual)
        self.load_entries()
        return rx.toast.info(
            f"Curso Publicado {self.paralelo} {self.modalidad} se ha adicionado.",
            position="bottom-right",
        )

        # # print(f"contenido :: {str(self.archivo_contenido_actual)}")
        # # print(f"video :: {str(self.archivo_video_corto_actual)}")
        # # print(f"portada :: {str(self.archivo_img_portada_actual)}")
        # # print(f"logo :: {str(self.archivo_logo_actual)}")
        # #async with self:
        # fecha_de_registro=datetime.now()
        # curso_nuevo = CursoPublicado(
        #     titulo=self.titulo,
        #     nivel=self.nivel,
        #     descripcion=self.descripcion,

        #     esta_eliminado=False,
        #     fecha_hora_registro=fecha_de_registro,
        #     esta_modificado=False,
        #     #registrador_id=

        # )

        
        
        # self.load_entries()
        # return rx.toast.info(
        #     f"CursoPublicado {self.curso_actual.titulo} {self.curso_actual.nivel} se ha adicionado.",
        #     position="bottom-right",
        # ) 
    
    def update_curso_to_db(self):
        
        print("   lllllllllllllllll             update_curso_to_db  ")
        # print(f"titulo : {self.curso_actual.titulo}")
        # print(f"nivel :  {self.curso_actual.nivel}")
        # print(f"descripcion: {self.curso_actual.descripcion}")

        # print(f"contenido :: {str(self.archivo_contenido_actual)}")
        # print(f"video :: {str(self.archivo_video_corto_actual)}")
        # print(f"portada :: {str(self.archivo_img_portada_actual)}")
        # print(f"logo :: {str(self.archivo_logo_actual)}")
        # fecha_de_registro=datetime.now()

        # with Session(engine) as sesion:
        #     if self.titulo!=self.titulo_original or self.nivel!=self.nivel_original or self.descripcion!=self.descripcion_original:
        #         curso_ = sesion.exec(
        #             select(CursoPublicado).where(CursoPublicado.id == self.curso_actual.id)
        #         ).first()

        #         #creamos una copia
        #         curso_copia=CursoPublicado(
        #             titulo=curso_.titulo,
        #             nivel=curso_.nivel,
        #             descripcion=curso_.descripcion,

        #             esta_eliminado=True,
        #             fecha_hora_registro=fecha_de_registro,
        #             esta_modificado=curso_.esta_modificado,
        #             #registrador_id=
        #             registro_id=curso_.id
        #         )
        #         sesion.add(curso_copia)

        #         #modificacmos el registro
        #         curso_.titulo=self.titulo
        #         curso_.nivel=self.nivel
        #         curso_.descripcion=self.descripcion

        #         curso_.esta_eliminado=False
        #         curso_.fecha_hora_registro=fecha_de_registro
        #         curso_.esta_modificado=True
        #         #curso_.registrador_id=

        #         sesion.add(curso_)
        #         sesion.commit()
        #         sesion.refresh(curso_)
        #     #self.curso_actual = curso_
        #     #####################################3
            

        #     if self.archivo_logo_actual.id!=self.archivo_logo_original.id and self.archivo_logo_actual.es_elegido:
                
        #         curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == self.curso_actual.curso_archivo_id_logo_id)
        #         ).first()
        #         #print(f"ver consulta: {curso_tiene_archivo}  es elegido: {self.archivo_logo_actual.es_elegido}")
        #         if curso_tiene_archivo is None :
        #             #creamos un nuevo registro
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo="logo",
        #                 fecha_registro=fecha_de_registro,
        #                 curso_id=self.curso_actual.id,
        #                 archivo_id=self.archivo_logo_actual.id,
        #                 #registrador_id=
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #         else:  
        #             #creamos una copia del curso_publicadoTieneCursoPublicado original
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo=curso_tiene_archivo.tipo_uso_archivo,
        #                 fecha_registro=curso_tiene_archivo.fecha_registro,
        #                 curso_id=curso_tiene_archivo.curso_id,
        #                 archivo_id=curso_tiene_archivo.archivo_id,
        #                 esta_eliminado=True,
        #                 esta_modificado=curso_tiene_archivo.esta_modificado,
        #                 #registrador_id=
        #                 registro_id=  curso_tiene_archivo.id
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #             #seleccionamos el registro curso_tiene_archivo
        #             curso_tiene_archivo.archivo_id=self.archivo_logo_actual.id
        #             curso_tiene_archivo.curso_id=self.curso_actual.id
        #             curso_tiene_archivo.fecha_registro=fecha_de_registro
        #             curso_tiene_archivo.tipo_uso_archivo="logo"
        #             curso_tiene_archivo.esta_eliminado=False
        #             curso_tiene_archivo.esta_modificado=True
        #             #curso_tiene_archivo.registrador_id=
        #             sesion.add(curso_tiene_archivo)
        #             sesion.commit()
        #             sesion.refresh(curso_tiene_archivo)
        #     #########     verificar cambios en imagen de  portada
        #     if self.archivo_img_portada_actual.id!=self.archivo_img_portada_original.id and self.archivo_img_portada_actual.es_elegido:
                
        #         curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == self.curso_actual.curso_archivo_id_portada_id)
        #         ).first()
        #         #print(f"\n\n\n ver consulta: {curso_tiene_archivo} es elegido: {self.archivo_img_portada_actual.es_elegido}")
        #         if curso_tiene_archivo is None :
        #             #creamos un nuevo registro
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo="portada",
        #                 fecha_registro=fecha_de_registro,
        #                 curso_id=self.curso_actual.id,
        #                 archivo_id=self.archivo_img_portada_actual.id,
        #                 #registrador_id=
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #         else:  
        #             #creamos una copia del curso_publicadoTieneCursoPublicado original
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo=curso_tiene_archivo.tipo_uso_archivo,
        #                 fecha_registro=curso_tiene_archivo.fecha_registro,
        #                 curso_id=curso_tiene_archivo.curso_id,
        #                 archivo_id=curso_tiene_archivo.archivo_id,
        #                 esta_eliminado=True,
        #                 esta_modificado=curso_tiene_archivo.esta_modificado,
        #                 #registrador_id=
        #                 registro_id=  curso_tiene_archivo.id
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #             #seleccionamos el registro curso_tiene_archivo
        #             curso_tiene_archivo.archivo_id=self.archivo_img_portada_actual.id
        #             curso_tiene_archivo.curso_id=self.curso_actual.id
        #             curso_tiene_archivo.fecha_registro=fecha_de_registro
        #             curso_tiene_archivo.tipo_uso_archivo="portada"
        #             curso_tiene_archivo.esta_eliminado=False
        #             curso_tiene_archivo.esta_modificado=True
        #             #curso_tiene_archivo.registrador_id=
        #             sesion.add(curso_tiene_archivo)
        #             sesion.commit()
        #             sesion.refresh(curso_tiene_archivo)
        #     ######### verificamos cambios en el archivvo contenido
        #     if self.archivo_contenido_actual.id!=self.archivo_contenido_original.id and self.archivo_contenido_actual.es_elegido:
                
        #         curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == self.curso_actual.curso_archivo_id_contenido_id)
        #         ).first()
        #         # print(f"\n\n\n ver consulta: {curso_tiene_archivo} es elegido : {self.archivo_contenido_actual.es_elegido}")
        #         # print(f"\n\n archivo_contenido_actual{self.archivo_contenido_actual} ")
        #         # print(f"\n\n archivo_contenido_original{self.archivo_contenido_original} ")

        #         if curso_tiene_archivo is None :
        #             #creamos un nuevo registro
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo="contenido",
        #                 fecha_registro=fecha_de_registro,
        #                 curso_id=self.curso_actual.id,
        #                 archivo_id=self.archivo_contenido_actual.id,
        #                 #registrador_id=
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #         else:  
        #             #creamos una copia del curso_publicadoTieneCursoPublicado original
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo=curso_tiene_archivo.tipo_uso_archivo,
        #                 fecha_registro=curso_tiene_archivo.fecha_registro,
        #                 curso_id=curso_tiene_archivo.curso_id,
        #                 archivo_id=curso_tiene_archivo.archivo_id,
        #                 esta_eliminado=True,
        #                 esta_modificado=curso_tiene_archivo.esta_modificado,
        #                 #registrador_id=
        #                 registro_id=  curso_tiene_archivo.id
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #             #seleccionamos el registro curso_tiene_archivo
        #             curso_tiene_archivo.archivo_id=self.archivo_contenido_actual.id
        #             curso_tiene_archivo.curso_id=self.curso_actual.id
        #             curso_tiene_archivo.fecha_registro=fecha_de_registro
        #             curso_tiene_archivo.tipo_uso_archivo="contenido"
        #             curso_tiene_archivo.esta_eliminado=False
        #             curso_tiene_archivo.esta_modificado=True
        #             #curso_tiene_archivo.registrador_id=
        #             sesion.add(curso_tiene_archivo)
        #             sesion.commit()
        #             sesion.refresh(curso_tiene_archivo)
        #     #    verificamos cambios en archivo de video
        #     if self.archivo_video_corto_actual.id!=self.archivo_video_corto_original.id  and self.archivo_video_corto_actual.es_elegido:
                
        #         curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == self.curso_actual.curso_archivo_id_video_id)
        #         ).first()
        #         #print(f"ver consulta: {curso_tiene_archivo}  es elegido : {self.archivo_video_corto_actual.es_elegido}")
        #         if curso_tiene_archivo is None:
        #             #creamos un nuevo registro
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo="video",
        #                 fecha_registro=fecha_de_registro,
        #                 curso_id=self.curso_actual.id,
        #                 archivo_id=self.archivo_video_corto_actual.id,
        #                 #registrador_id=
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #         else:        
        #             #creamos una copia del curso_publicadoTieneCursoPublicado original
        #             nuevo_registro=CursoPublicadoTieneCursoPublicado(
        #                 tipo_uso_archivo=curso_tiene_archivo.tipo_uso_archivo,
        #                 fecha_registro=curso_tiene_archivo.fecha_registro,
        #                 curso_id=curso_tiene_archivo.curso_id,
        #                 archivo_id=curso_tiene_archivo.archivo_id,
        #                 esta_eliminado=True,
        #                 esta_modificado=curso_tiene_archivo.esta_modificado,
        #                 #registrador_id=
        #                 registro_id=  curso_tiene_archivo.id
        #             )
        #             sesion.add(nuevo_registro)
        #             sesion.commit()
        #             #seleccionamos el registro curso_tiene_archivo
        #             curso_tiene_archivo.archivo_id=self.archivo_video_corto_actual.id
        #             curso_tiene_archivo.curso_id=self.curso_actual.id
        #             curso_tiene_archivo.fecha_registro=fecha_de_registro
        #             curso_tiene_archivo.tipo_uso_archivo="video"
        #             curso_tiene_archivo.esta_eliminado=False
        #             curso_tiene_archivo.esta_modificado=True
        #             #curso_tiene_archivo.registrador_id=
        #             sesion.add(curso_tiene_archivo)
        #             sesion.commit()
        #             sesion.refresh(curso_tiene_archivo)
            
        # self.load_entries()
        # #vaciar_listas_de_archivos_elegidos
        # return rx.toast.info(
        #     f"CursoPublicado {self.curso_actual.titulo} {self.curso_actual.nivel} se ha actualizado.",
        #     position="bottom-right",
        # )

    # def crear_una_copia_curso_tiene_archivo_a_eliminar(self, sesion:Session,curso_tiene_archivo:CursoPublicadoTieneCursoPublicado,fecha_de_registro:datetime):
    #     #creamos una copia del curso_publicadoTieneCursoPublicado original
    #                 nuevo_registro=CursoPublicadoTieneCursoPublicado(
    #                     tipo_uso_archivo=curso_tiene_archivo.tipo_uso_archivo,
    #                     fecha_registro=curso_tiene_archivo.fecha_registro,
    #                     curso_id=curso_tiene_archivo.curso_id,
    #                     archivo_id=curso_tiene_archivo.archivo_id,
    #                     esta_eliminado=True,
    #                     esta_modificado=curso_tiene_archivo.esta_modificado,
    #                     #registrador_id=
    #                     registro_id=  curso_tiene_archivo.id
    #                 )
    #                 sesion.add(nuevo_registro)
    #                 #sesion.commit()
    #                 #seleccionamos el registro curso_tiene_archivo

    #                 curso_tiene_archivo.fecha_registro=fecha_de_registro
    #                 curso_tiene_archivo.esta_eliminado=True
    #                 curso_tiene_archivo.esta_modificado=True
    #                 #curso_tiene_archivo.registrador_id=
    #                 sesion.add(curso_tiene_archivo)
    #                 sesion.commit()
    #                 sesion.refresh(curso_tiene_archivo)

    def delete_curso_publicado(self, curso_eliminar: CursoPublicado):
        """Delete a customer from the database."""
        print("delete_curso_publicado")
        # fecha_de_registro=datetime.now()
        # with Session(engine) as sesion:
        #     _curso_ = sesion.exec(select(CursoPublicado).where(CursoPublicado.id == curso_eliminar.id)).first()
        #         #creamos una copia
        #     curso_copia=CursoPublicado(
        #             titulo=_curso_.titulo,
        #             nivel=_curso_.nivel,
        #             descripcion=_curso_.descripcion,

        #             esta_eliminado=True,
        #             fecha_hora_registro=_curso_.fecha_hora_registro,
        #             esta_modificado=_curso_.esta_modificado,
        #             #registrador_id=
        #             registro_id=_curso_.id
        #         )
        #     sesion.add(curso_copia)
        #     #sesion.commit()
        #     #modificacmos el registro
        #     _curso_.esta_eliminado=True
        #     _curso_.fecha_hora_registro=fecha_de_registro
        #     _curso_.esta_modificado=True
        #     #_curso_.registrador_id=

        #     sesion.add(_curso_)
        #     sesion.commit()
        #     sesion.refresh(_curso_)
            
        #     curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == curso_eliminar.curso_archivo_id_video_id)
        #         ).first()
        #     if not(curso_tiene_archivo is None):
        #         self.crear_una_copia_curso_tiene_archivo_a_eliminar(sesion=sesion,curso_tiene_archivo=curso_tiene_archivo,fecha_de_registro=fecha_de_registro)
            
        #     curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == curso_eliminar.curso_archivo_id_contenido_id)
        #         ).first()
        #     if not(curso_tiene_archivo is None):
        #         self.crear_una_copia_curso_tiene_archivo_a_eliminar(sesion=sesion,curso_tiene_archivo=curso_tiene_archivo,fecha_de_registro=fecha_de_registro)
        #     curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == curso_eliminar.curso_archivo_id_portada_id)
        #         ).first()
        #     if not(curso_tiene_archivo is None):
        #         self.crear_una_copia_curso_tiene_archivo_a_eliminar(sesion=sesion,curso_tiene_archivo=curso_tiene_archivo,fecha_de_registro=fecha_de_registro)
        #     curso_tiene_archivo=sesion.exec(
        #             select(CursoPublicadoTieneCursoPublicado).where(CursoPublicadoTieneCursoPublicado.id == curso_eliminar.curso_archivo_id_logo_id)
        #         ).first()
        #     if not(curso_tiene_archivo is None):
        #         self.crear_una_copia_curso_tiene_archivo_a_eliminar(sesion=sesion,curso_tiene_archivo=curso_tiene_archivo,fecha_de_registro=fecha_de_registro)
          
            
        #     # sesion.delete(_curso_)
        #     # sesion.commit()
        # self.load_entries()
        # return rx.toast.info(
        #     f"CursoPublicado {self.curso_actual.titulo} {self.curso_actual.nivel} se ha Eliminado.",
        # )
    
    

    # def update_archivo_to_db(self, form_data: dict):
    #     # print("   lllllllllllllllll             update_costo_to_db  ")
    #     # print(form_data)
    #     pass
    #     # with Session(engine) as sesion:
    #     #     archivo_ = sesion.exec(
    #     #         select(CursoPublicado).where(CursoPublicado.id == self.curso_actual.id)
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
    #     #         #archivo_.grupo_curso_publicado=form_data["grupo_curso_publicado"]
    #     #         sesion.add(archivo_)
    #     #         sesion.commit()
    #     #         sesion.refresh(archivo_)
    #     #         self.curso_actual = archivo_
    #     # self.load_entries()
    #     # return rx.toast.info(
    #     #     f"CursoPublicado {self.curso_actual.nombre}.{self.curso_actual.extension} se ha actualizado.",
    #     #     position="bottom-right",
    #     # )


    # def delete_archivo(self, archivo_eliminar: CursoPublicado):
    #     """Delete a customer from the database."""
    #     with Session(engine) as sesion:
    #         _archivo_ = sesion.exec(select(CursoPublicado).where(CursoPublicado.id == archivo_eliminar.id)).first()
    #         sesion.delete(_archivo_)
    #         sesion.commit()
    #     self.load_entries()
    #     return rx.toast.info(
    #          f"CursoPublicado {archivo_eliminar.nombre}.{archivo_eliminar.extension}  se ha Eliminado.",
    #     )
    # @rx.var(cache=True)
    # def get_age_salary_chart_data(self) -> list[dict]:
    #     age_salary_data = {}
    #     age_count = {}

    #     for CursoPublicado in self.cursos_publicados:
    #         if (
    #             not pd.isna(CursoPublicado.age)
    #             and not pd.isna(CursoPublicado.salary)
    #             and CursoPublicado.team in self.selected_items["teams"]
    #             and CursoPublicado.college in self.selected_items["colleges"]
    #             and CursoPublicado.position in self.selected_items["positions"]
    #             and self.age[0] <= CursoPublicado.age <= self.age[1]
    #             and self.salary[0] <= float(CursoPublicado.salary) <= self.salary[1]
    #         ):
    #             age = CursoPublicado.age
    #             if age not in age_salary_data:
    #                 age_salary_data[age] = 0
    #                 age_count[age] = 0

    #             age_salary_data[age] += float(CursoPublicado.salary)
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

    #     for CursoPublicado in self.cursos_publicados:
    #         if (
    #             not pd.isna(CursoPublicado.position)
    #             and not pd.isna(CursoPublicado.salary)
    #             and CursoPublicado.team in self.selected_items["teams"]
    #             and CursoPublicado.college in self.selected_items["colleges"]
    #             and CursoPublicado.position in self.selected_items["positions"]
    #             and self.age[0] <= CursoPublicado.age <= self.age[1]
    #             and self.salary[0] <= float(CursoPublicado.salary) <= self.salary[1]
    #         ):
    #             position = CursoPublicado.position
    #             if position not in position_salary_data:
    #                 position_salary_data[position] = 0
    #                 position_count[position] = 0

    #             position_salary_data[position] += float(CursoPublicado.salary)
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

    #     for CursoPublicado in self.cursos_publicados:
    #         if (
    #             not pd.isna(CursoPublicado.team)
    #             and not pd.isna(CursoPublicado.salary)
    #             and CursoPublicado.team in self.selected_items["teams"]
    #             and CursoPublicado.college in self.selected_items["colleges"]
    #             and CursoPublicado.position in self.selected_items["positions"]
    #             and self.age[0] <= CursoPublicado.age <= self.age[1]
    #             and self.salary[0] <= float(CursoPublicado.salary) <= self.salary[1]
    #         ):
    #             team = CursoPublicado.team
    #             if team not in team_salary_data:
    #                 team_salary_data[team] = 0
    #                 team_count[team] = 0

    #             team_salary_data[team] += float(CursoPublicado.salary)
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

    #     for CursoPublicado in self.cursos_publicados:
    #         if (
    #             not pd.isna(CursoPublicado.college)
    #             and not pd.isna(CursoPublicado.salary)
    #             and CursoPublicado.team in self.selected_items["teams"]
    #             and CursoPublicado.college in self.selected_items["colleges"]
    #             and CursoPublicado.position in self.selected_items["positions"]
    #             and self.age[0] <= CursoPublicado.age <= self.age[1]
    #             and self.salary[0] <= float(CursoPublicado.salary) <= self.salary[1]
    #         ):
    #             college = CursoPublicado.college
    #             if college not in college_salary_data:
    #                 college_salary_data[college] = 0
    #                 college_count[college] = 0

    #             college_salary_data[college] += float(CursoPublicado.salary)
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

    #     for CursoPublicado in self.cursos_publicados:
    #         if (
    #             not pd.isna(CursoPublicado.team)
    #             and not pd.isna(CursoPublicado.age)
    #             and CursoPublicado.team in self.selected_items["teams"]
    #             and CursoPublicado.college in self.selected_items["colleges"]
    #             and CursoPublicado.position in self.selected_items["positions"]
    #             and self.age[0] <= CursoPublicado.age <= self.age[1]
    #             and self.salary[0] <= float(CursoPublicado.salary) <= self.salary[1]
    #         ):
    #             team = CursoPublicado.team
    #             if team not in team_age_data:
    #                 team_age_data[team] = []
    #                 team_count[team] = 0

    #             team_age_data[team].append(CursoPublicado.age)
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

    #     for CursoPublicado in self.cursos_publicados:
    #         if (
    #             not pd.isna(CursoPublicado.position)
    #             and not pd.isna(CursoPublicado.age)
    #             and CursoPublicado.team in self.selected_items["teams"]
    #             and CursoPublicado.college in self.selected_items["colleges"]
    #             and CursoPublicado.position in self.selected_items["positions"]
    #             and self.age[0] <= CursoPublicado.age <= self.age[1]
    #             and self.salary[0] <= float(CursoPublicado.salary) <= self.salary[1]
    #         ):
    #             position = CursoPublicado.position
    #             if position not in position_age_data:
    #                 position_age_data[position] = []
    #                 position_count[position] = 0

    #             position_age_data[position].append(CursoPublicado.age)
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
