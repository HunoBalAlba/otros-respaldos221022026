import reflex as rx
#from .player import Player
#from ..model.p_u_model import PersonaUsuario
from random import *
from ..model.usuario_model import Usuario
from ..model.person_model import Persona
#from ..model.p_u_model import PersonaUsuario

from ..model.detalle_estudiante_model import DetalleEstudiante
from ..model.registrar_p_a_model import Registro
from ..model.curso_model import Curso

from ..model.detalle_curso_model import DetalleCurso
from ..model.pago_model import Pago
from ..model.inscripcion_model import Inscripcion

import asyncio
import time

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc,and_

from datetime import date
from datetime import datetime


from ..model.instructor_model import Instructor
from ..model.paquete_model import Paquete
from ..model.horario_model import Horario
from ..model.laboratorio_model import Laboratorio
from ..model.costo_model import Costo
from ..model.historial_model import Historial
from ..model.estudiante_model import Estudiante

from reflex.components.radix.themes.base import (
    LiteralAccentColor,
)

#from .data_items import all_items
#import pandas as pd
import numpy as np
from typing import List, Dict

#nba_csv = "nbastats.csv"

lista_colores:list[LiteralAccentColor] = ['tomato', 'red', 'ruby', 'crimson', 'pink', 'plum', 'purple', 'violet', 'iris', 'indigo', 'blue', 'cyan', 'teal', 'jade', 'green', 'grass', 'brown', 'orange', 'sky', 'mint', 'lime', 'yellow', 'amber', 'gold', 'bronze', 'gray']

from reflex.components.radix.themes.base import LiteralAccentColor 
class IncripcionCursosState(rx.State):
    """The app state."""

    loader: bool=False
    error=False
    error_save_user=True

    search_value: str = ""

    lista_curso_vigente_detallate:list[DetalleEstudiante]=[]
    dic_cursos_vigente_detalle: Dict[str, int] ={"Word I - Lic Juan Lopez - A":1}
    selected_items: list[str] = []#
    un_selected_items: list[str] = []#
    todos_items:list[str] = []#

    id_estudiante_seleccionado:int=0
    dic_cursos_estudiante_seleccionado:Dict[int, List] ={0:[]}
    dic_cursos_estudiante_seleccionado_cadena:Dict[int, List] ={0:[]}
    dic_cursos_con_estudiantes:Dict[str, List] ={"Word I - Lic Juan Lopez - A":[]}

    lista_cursos_vigentes_db:list[DetalleCurso]=[]

    dic_cursos_vigente_detalle_color: Dict[str, str] ={"Word I - Lic Juan Lopez - A":"teal"}
    

    #lista_cursos_cadena


    lista_estudiantes:list[DetalleEstudiante]=[]
    lista_cursos_vigentes:list[Curso]=[]
    lista_cursos_vigentes_str:list[str]=[]

    lista_cursos_abiertos_detalle: list[DetalleCurso] = []
    

    Cursos_dict: Dict[str, LiteralAccentColor] = {
    "A": "blue",
    "B": "green",
    "C": "red",
    "D": "yellow",
    "E": "purple",
    }
   
    # Teams

    teams_dict: Dict[str, LiteralAccentColor] = {
        "Boston Celtics": "green",
        
        "Dallas Mavericks": "blue",
        "Houston Rockets": "red",
        "Memphis Grizzlies": "blue",
        "New Orleans Pelicans": "blue",
        "San Antonio Spurs": "gray",
    }

    teams_list = list(teams_dict.keys())

    # Positions

    position_dict: Dict[str, LiteralAccentColor] = {
        #"PG": "blue",
        # "SG": "green",
        # "SF": "red",
        # "PF": "yellow",
        # "C": "purple",
    }
    modalidad_dic: Dict[str, LiteralAccentColor] = {
        "Presencial": "teal",
        "Semipresencial": "green",
        "virtual": "red",
    }
    estado_curso_dic: Dict[str, LiteralAccentColor] = {
        "Abierto": "yellow",
        "En Curso": "teal",
        "Finalizado": "red",
    }

    positions_list = list(position_dict.keys())

    # College

    college_dict: Dict[str, LiteralAccentColor] = {
        "Texas": "orange",
        "Marquette": "blue",
        
        "Lehigh": "brown",
        "Westchester CC": "blue",
        "Dayton": "red",
        "Butler": "blue"
    }

    college_list = list(college_dict.keys())

    all_items = {
        "teams": teams_list,
        "positions": positions_list,
        "colleges": college_list
    }

    # selected_items: Dict[str, List] = (
    #     all_items  # We add all items to the selected items by default
    # )
    
    estudiante_selecionado:bool=False

    nombre_completo:str=""

    persona_id:int=-1
    id_admin:int=-1
    
    nombre:str=""
    paterno:str=""
    materno:str=""
    ci:str=""
    tipo_u:str=""
    usuario_id:int

    id_estudiante:int


    def cambiar_nombre(self,id_estudiante,id_admin,nombre,paterno,materno,ci,tipo_u):
        self.setvar("estudiante_selecionado",True)
        print("id id_estudiante: ", id_estudiante)
        print(" id admin: ", id_admin)
        print("tipo de ususario : ",tipo_u)
        #self.usuario_id=persona_id
        #self.persona_id=persona_id
        self.id_estudiante=id_estudiante
        
        self.id_admin=id_admin
        self.nombre=nombre
        self.paterno=paterno
        self.materno=materno
        self.ci=ci
        self.tipo_u=tipo_u

        self.id_estudiante_seleccionado=id_estudiante

        
        self.un_selected_items.clear()
        self.un_selected_items.extend(self.todos_items)
        ####### estudiante y cursos inscritos
        self.estudiante_con_cursos_inscritos(self.id_estudiante_seleccionado)
        self.clear_selected()

        

        #self.obtener_id_estudiante(persona_id)
        self.nombre_completo=nombre+" "+paterno+" "+materno

        self.search_value=self.nombre_completo
        
        print("nombre completo: ", self.nombre_completo)
    #@rx.var

    def estudiante_con_cursos_inscritos(self,id_estudiante:int):
        
        
        engine=connect()
        with Session(engine) as session:
            

            #print("2222222  e ede datos  solo estudiantes desde la bse de datos")
            query = select(Persona,Usuario,Estudiante,Inscripcion,Curso).where(and_(Usuario.tipo_u=="Estudiante"
                                                                                    ,Estudiante.id==id_estudiante
                                                                                    ,Estudiante.usuario_id==Usuario.id
                                                                                    ,Persona.id==Usuario.persona_id
                                                                                    ,Inscripcion.estudiante_id==Estudiante.id
                                                                                    ,Inscripcion.curso_id==Curso.id
                                                                                    ,Curso.estado=="En Curso"))
            
            person_usuarios_ss = session.exec(query).all()
            self.dic_cursos_estudiante_seleccionado.clear()
            self.dic_cursos_estudiante_seleccionado_cadena.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            # print("\n\n\n\n              person_usuarios_ss ")
            # print(person_usuarios_ss)
            # print("\n\n\n\n")
            lista_cod_curso=[]
            
            for P, U,ee,ins,cc in person_usuarios_ss:
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #print(ee)
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #self.users.append(P)
                    #print("............................................................")
                    
                    ######print(PersoUsua)
                    lista_cod_curso.append(cc.id)
            self.dic_cursos_estudiante_seleccionado.update({id_estudiante:lista_cod_curso})
            print("11111111111111111          dic_cursos_estudiante_seleccionado                         111111111111111")
            print(self.dic_cursos_estudiante_seleccionado)
            print("\n\n\n")
            lista_cadena_curso=[]
            
            for id_c in self.dic_cursos_estudiante_seleccionado[id_estudiante]:
                for a in self.lista_cursos_vigentes_db:
                    if id_c==a.id:
                        lista_cadena_curso.append(f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}")
            self.dic_cursos_estudiante_seleccionado_cadena.update({id_estudiante:lista_cadena_curso})
            print("22222222222          dic_cursos_estudiante_seleccionado_cadena                         2222222222")
            print(self.dic_cursos_estudiante_seleccionado_cadena)
            print("\n\n\n")
                 
            for a in self.dic_cursos_estudiante_seleccionado_cadena[id_estudiante]:
                print(a)
                if a in self.un_selected_items:
                    self.un_selected_items.remove(a)  
                
            print("self.un_selected_items")
            print(self.un_selected_items)   
                 
    def cargar_Cursos_vigentes_db_a_la_lista(self) :
        engine=connect()
        with Session(engine) as session:

            query = select(Curso,Instructor,Usuario,Persona,Paquete,Laboratorio,Costo).where(and_(
                Curso.estado=="En Curso"
                ,Curso.instructor_id==Instructor.id
                ,Instructor.usuario_id==Usuario.id
                ,Persona.id==Usuario.persona_id
                ,Curso.paquete_id==Paquete.id
                ,Curso.laboratorio_id==Laboratorio.id
                ,Curso.costo_id==Costo.id))

            person_usuarios_ss = session.exec(query).all()
            self.lista_cursos_vigentes_db.clear()
            
            for cur,ii,uu,per,paq,lab,cost in person_usuarios_ss:
                    
                    dd_curso=DetalleCurso(id=cur.id
                                          ,paralelo=cur.paralelo
                                          ,fecha_inicio=cur.fecha_inicio
                                          ,duracion=cur.duracion
                                          ,modalidad=cur.modalidad
                                          ,descripcion=cur.descripcion
                                          ,horario=cur.horario
                                          ,estado=cur.estado

                                          ,instructor_id=ii.id
                                          ,enlace_cv=ii.enlace_cv
                                          ,nro_contrato=ii.nro_contrato
                                          ,usuario_id=ii.usuario_id

                                          ,nombre_i=per.nombre
                                          ,paterno=per.paterno
                                          ,materno=per.materno

                                          ,paquete_id=paq.id
                                          ,titulo=paq.titulo
                                          ,nivel=paq.nivel
                                          ,nombre_archivo=paq.nombre_archivo
                                          ,descripcion_p=paq.descripcion
                                          ,nombre_logo=paq.nombre_logo

                                          ,laboratorio_id=lab.id
                                          ,nombre=lab.nombre
                                          ,cupo=lab.cupo
                                          ,ubicacion_gps=lab.ubicacion_gps
                                          ,direccion=lab.direccion

                                          ,costo_id=cost.id
                                          ,monto=cost.monto
                                          ,moneda=cost.moneda
                                          ,descripcion_costo=cost.descripcion
                                        )
                    #print(PersoUsua)
                    self.lista_cursos_vigentes_db.append(dd_curso)

            print("::::::::::::::::                     lista_cursos_vigentes_db                         ::::::::::::::::::::::::::::::::::::::")
            print("cantidad de cursos vigentes: ",len(self.lista_cursos_vigentes_db))
        #self.reset_atributos(),

    def verifiacar_si_son_iguales(self):
         #print("Son igualesssssssssssssss  ",self.search_value,"    ===    ",self.nombre_completo)
         return self.search_value==self.nombre_completo
    
    def reset_atributos(self):
        self.setvar("nombre", "")
        self.setvar("paterno", "")
        self.setvar("materno", "")
        self.setvar("ci", "")
        self.setvar("tipo_u", "")
        self.setvar("estudiante_selecionado",False)

        self.setvar("search_value", "")
        self.setvar("id_estudiante_seleccionado", False)

        self.setvar("nombre_completo", "")
        self.setvar("loader", False)
        self.setvar("error", False)
        self.setvar("error_save_user", True)
        ##########
        self.setvar("persona_id", -1)
        self.setvar("id_admin", -1)




    #@rx.var
    def search_value_es_vacio(self) -> bool:
        #self.reset_atributos()
        return self.lista_estudiantes
    @rx.var
    def getListaEstudiantes(self) -> list[DetalleEstudiante]:
        return self.lista_estudiantes
    @rx.var
    def lista_estudiantes_no_vacia(self)->bool:
        return len(self.lista_estudiantes)!=0 and self.search_value!=""
    #@rx.var(cache=True, initial_value=[])

    @rx.var
    def obtener_lista_estudiantes(self) -> list[DetalleEstudiante]:
        return  self.lista_estudiantes

    @rx.var(cache=True)
    def filtered_sorted_items(self) -> List[DetalleEstudiante]:
        items = self.lista_estudiantes

        # Filter items based on search value
        if self.search_value:
            search_value = self.search_value.lower()
            items = [
                item
                for item in items
                if any(
                    search_value in str(getattr(item, attr)).lower()
                    for attr in [
                        "nombre",
                        "paterno",
                        "materno",
                        "ci",
                    ]
                    
                )
                
            ]
        
        return items
    #@rx.var
    # def obtener_lista_estudiantes_33(self) :
    #     #self.set_search_value
    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("333333333      cargar de la bas ede              datos obtener_lista_estudiantes ")
    #         query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
    #         if self.search_value != "":
    #             search_value = (
    #                 f"%{self.search_value.lower()}%"
    #             )
    #             #if tipo_usuario!="Tutor":
    #             query = query.where(
    #                     or_(
    #                         Persona.nombre.ilike(search_value),
    #                         Persona.paterno.ilike(search_value),
    #                         Persona.materno.ilike(search_value),
    #                         Persona.ci.ilike(
    #                             search_value
    #                         ),
                            
    #                         Usuario.username.ilike(search_value),
    #                         #Usuario.email.ilike(search_value),
                            
    #                     )
    #                 )
                
    #         person_usuarios_ss = session.exec(query).all()
    #         self.lista_estudiantes.clear()
    #         #self.users.clear()
    #         #if tipo_usuario!="Tutor":
    #         for P, U in person_usuarios_ss:
    #                 #self.users.append(P)
    #                 #print("............................................................")
    #                 PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
    #                 #print(PersoUsua)
    #                 self.lista_estudiantes.append(PersoUsua)
            
    #         #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            
    #     #return  self.lista_estudiantes

    def cargar_cursos_para_seleccionar(self):
        self.dic_cursos_vigente_detalle.clear()

        self.selected_items.clear()
        self.dic_cursos_vigente_detalle_color.clear()
        self.un_selected_items.clear()
        self.todos_items.clear()
        for a in self.lista_cursos_abiertos_detalle:
            self.dic_cursos_vigente_detalle.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":a.id})
            self.un_selected_items.append(f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}")
            self.todos_items.append(f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}")
            self.dic_cursos_vigente_detalle_color.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":np.random.choice(lista_colores)})

            #print(self.un_selected_items)
             

    def cargar_estudiantes_a_la_lista_22(self) -> list[DetalleEstudiante]:
        self.cargar_Cursos_vigentes_db_a_la_lista()
        self.cargar_cursos_vigentes_detalle_db()
        self.cargar_cursos_para_seleccionar()

        #self.cargar_cursos_a_la_lista()

        #self.cargar_cursos_abiertos()

        #print("////////////////////////////////////")
        #print(self.lista_cursos_vigentes)
        
        #self.reset_atributos(),
        #self.estudiante_selecionado=True
        engine=connect()
        with Session(engine) as session:
            

            #print("2222222  e ede datos  solo estudiantes desde la bse de datos")
            query = select(Persona,Usuario,Estudiante).where(and_(Usuario.tipo_u=="Estudiante",Estudiante.usuario_id==Usuario.id,Persona.id==Usuario.persona_id))
            
            person_usuarios_ss = session.exec(query).all()
            self.lista_estudiantes.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            # print("\n\n\n\n              person_usuarios_ss ")
            # print(person_usuarios_ss)
            # print("\n\n\n\n")

            for P, U,ee in person_usuarios_ss:
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #print(ee)
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #self.users.append(P)
                    #print("............................................................")
                    PersoUsua=DetalleEstudiante(id=ee.id
                                                ,ci=P.ci
                                                ,nombre=P.nombre
                                                ,paterno=P.paterno
                                                ,materno=P.materno
                                                ,sexo=P.sexo
                                                ,fecha_n=P.fecha_n
                                                
                                                ,tipo_u=U.tipo_u
                                                ,celular=U.celular
                                                ,direccion=U.direccion
                                                ,email=U.email
                                                ,username=U.username
                                                ,password=U.password
                                                ,persona_id=U.persona_id
                                                #,id_estudiante=ee.id
                                                ,nro_registro=ee.nro_registro
                                                ,usuario_id=ee.usuario_id)
                    ######print(PersoUsua)
                    self.lista_estudiantes.append(PersoUsua)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")
        #self.reset_atributos(),
    
    def cargar_cursos_a_la_lista(self) -> list[Curso]:
        
        #self.reset_atributos(),
        #self.estudiante_selecionado=True
        engine=connect()
        with Session(engine) as session:
            
            print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
            query = select(Curso).where(Curso.estado=="En Curso")
            
            person_usuarios_ss = session.exec(query).all()
            self.lista_cursos_vigentes.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            
            for C in person_usuarios_ss:
                    #self.users.append(P)
                    self.lista_cursos_vigentes_str.append(str(C.paquete_id))
                    #print("............................................................")
                    #PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    self.lista_cursos_vigentes.append(C)
                    #print(C)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")
        #self.reset_atributos(),
    
    def add_selected(self, item: str):
        self.selected_items.append(item)
        

    def remove_selected(self,  item: str):
        self.selected_items.remove(item)

    # def add_all_selected(self, list_name: str):
    #     #self.cargar_cursos_abiertos()
    #     self.selected_items[list_name] = list(self.all_items[list_name])

    def clear_selected(self):
        #self.un_selected_items.extend(self.selected_items)
        self.selected_items.clear()

    # def random_selected(self, list_name: str):
    #     #self.cargar_cursos_abiertos()
    #     self.selected_items[list_name] = np.random.choice(
    #         self.all_items[list_name],
    #         size=np.random.randint(1, len(self.all_items[list_name]) + 1),
    #         replace=False,
    #     ).tolist()

    def cargar_cursos_abiertos(self):
          #selected_items: Dict[str, LiteralAccentColor] = {}
        Cursos_dict: Dict[str, LiteralAccentColor]={}
        lista_colore_literal:list[str]=['tomato', 'red', 'ruby', 'crimson', 'pink', 'plum', 'purple', 'violet', 'iris', 'indigo', 'blue', 'cyan', 'teal', 'jade', 'green', 'grass', 'brown', 'orange', 'sky', 'mint', 'lime', 'yellow', 'amber', 'gold', 'bronze', 'gray']

        #for cc in self.lista_cursos_abiertos_detalle:
        #    Cursos_dict.update(cc.titulo,choice(lista_colore_literal))
        #lista_cursos_data:Dict[int]=RecuperarRegistros.select_cursos_vigentes()
        self.position_dict= (dict((x.titulo, choice(lista_colore_literal)) for x in self.lista_cursos_abiertos_detalle))
        #self.position_dict.update(Cursos_dict)

###########################################

    def cargar_cursos_vigentes_detalle_db(self) -> list[DetalleCurso]:
        
        engine=connect()
        with Session(engine) as session:
        
            query = select(Curso,Instructor,Paquete,Laboratorio,Costo,Usuario,Persona).where(and_(Curso.instructor_id==Instructor.id
                                                                                                  ,Curso.estado=="En Curso"
                                                                                          ,Curso.paquete_id==Paquete.id
                                                                                          
                                                                                          ,Curso.laboratorio_id==Laboratorio.id
                                                                                          ,Curso.costo_id==Costo.id
                                                                                          ,Usuario.id==Instructor.usuario_id
                                                                                          ,Persona.id==Usuario.persona_id
                                                                                          ))
            
            person_usuarios_ss = session.exec(query).all()
            self.lista_cursos_abiertos_detalle.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            #query = select(Curso,Instructor,Paquete,Horario,Laboratorio,Costo).join(Curso) 
            # query = select(Curso,Instructor,Paquete,Horario,Laboratorio,Costo,Usuario,Persona
            for cc,ii,pp,ll,cost,uu,person in person_usuarios_ss:
            #for cc in person_usuarios_ss:
                    #self.users.append(P)
                    #print("...................................  cursos .........................")
                    # #print(cc)
                    # print(ii)
                    # print(pp)
                    # print(hh)
                    # print(ll)
                    # print(cost)
                    # print(uu)
                    # print(person)
                    #print("............................................................")
                    
                    detalle_curso=DetalleCurso(id=cc.id
                                               ,paralelo=cc.paralelo
                                               ,fecha_inicio=cc.fecha_inicio
                                               ,duracion=cc.duracion

                                               ,modalidad=cc.modalidad
                                               ,descripcion=cc.descripcion

                                               ,horario=cc.horario
                                               ,estado=cc.estado
                                               
                                               ,instructor_id=cc.instructor_id
                                               ,enlace_cv=ii.enlace_cv
                                               ,nro_contrato=ii.nro_contrato
                                               ,usuario_id=ii.usuario_id

                                               ,nombre_i=person.nombre
                                               ,paterno=person.paterno
                                               ,materno=person.materno

                                               ,paquete_id=cc.paquete_id
                                               ,titulo=pp.titulo
                                               ,nivel=pp.nivel
                                               ,nombre_archivo=pp.nombre_archivo
                                               ,descripcion_p=pp.descripcion
                                               ,nombre_logo=pp.nombre_logo

                                               ,laboratorio_id=cc.laboratorio_id
                                               ,nombre=ll.nombre
                                               ,cupo=ll.cupo
                                               ,ubicacion_gps=ll.ubicacion_gps
                                               ,direccion=ll.direccion

                                               ,costo_id=cc.costo_id
                                               ,monto=cost.monto
                                               ,moneda=cost.moneda
                                               ,descripcion_costo=cost.descripcion
                                               )
                    #print(PersoUsua)
                    self.lista_cursos_abiertos_detalle.append(detalle_curso)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")
            #print(self.lista_cursos_abiertos_detalle)
            print("cantidade de lista_cursos_abiertos_detalle : ",len(self.lista_cursos_abiertos_detalle))
            
            ###########################################
            
    @rx.var
    def validate_fields(self)->bool:
        
        return(
              len(self.selected_items)==0 
            or self.nombre==""
            
        )
    async def handlenotify(self):
        async with self:
            await asyncio.sleep(10)
            self.error=''
    

    @rx.event(background=True)
    async def crear_nueva_inscripcion(self,data:dict):

        async with self:
            try:
                
                fecha_actual = datetime.now()
                print("\n\n -------------------------------------------     crear_nueva_inscripcion      -------------------------------------------- ")
                print("fecha accct:::::     ",fecha_actual)
                print(" fecha cad      :.   ",str(fecha_actual))

                #for cc in self.lista_cursos_abiertos_detalle:
                #    print(f"id del curso   {cc.id}")
                
                for seleccionado_cc in self.selected_items:
                     print("curso :  ",seleccionado_cc)
                #token_pago:str=""
                id_cursos=[]
                for aaa in self.selected_items:
                     id_cursos.append(self.dic_cursos_vigente_detalle[aaa])
                     
                for cc in self.lista_cursos_abiertos_detalle:
                    #print(f"id del curso   {cc.id}")
                    if cc.id in id_cursos:
                        print(" id :  ",cc.id)
                        token_pago=str(datetime.now())
                        print("hola1")
                        pago_1=Pago(saldo=cc.monto,token=token_pago,pago_total=cc.monto)
                        print("hola 2")
                        self.crear_pago(pago_1)
                        print("hla 3")
                        time.sleep(1)
                        id_pago=self.obtener_id_pago(token_pago)
                        time.sleep(1)
                        inscr_=Inscripcion(pago_id=id_pago,fecha=str(datetime.now()),estudiante_id=self.id_estudiante,curso_id=cc.id)
                        self.crear_inscripcion(inscr_)

                        historial_nueva=Historial(fecha_evaluacion="",nota=0,estudiante_id=self.id_estudiante,curso_id=cc.id,fecha_cierre="")
                        self.crear_historial(historial_nueva)

                
                print("Nombre del Estudiante: ",self.nombre_completo)
                print("id del Estudiante: ",self.id_estudiante)

                #crear id de pago
                #crear un token de pago
                #token_pago=str(datetime.now())
                #pago_1=Pago(saldo=)
                #creamos una inscripcion


                self.reset_atributos()
                
                #return rx.toast.success(f"Se ha inscrita a {self.nombre_completo}")
                return rx.redirect("/index_a")
                
                
            except BaseException as be:
                    self.error_save_user=True
                    print(" errrrrrrrrrr   crear_nueva_inscripcion    ",be.args)
                    self.error=be.args
            #finally:
                #TableStateUsers.load_entries(TableStateUsers.tipo_user)
        await self.handlenotify()     

    def obtener_id_estudiante(self,persona_id:int):
        engine=connect()
        with Session(engine) as session:
            print("\n\n\n  persona__id: ",persona_id,"\n\n")
            query = select(Estudiante,Usuario).where(and_(Estudiante.usuario_id==Usuario.id,persona_id==Usuario.persona_id))
            
            person_usuarios_ss = session.exec(query).all()
            
            print("                   ______  ",person_usuarios_ss)
            for ee in person_usuarios_ss:
                    self.estudiante_id=ee.id
                    #print("...................................  cursos .........................")
                    print(ee)
                    #print(uu)
                   #print(pp)

    def obtener_id_pago(self,token:str)->int:
        engine=connect()
        with Session(engine) as session:
            query = select(Pago).where(Pago.token==token)
            person_usuarios_ss = session.exec(query).all()
            for pp in person_usuarios_ss:
                    return pp.id
##########################  usuario
    def crear_pago(self,pago:Pago):
        engine=connect()
        with Session(engine) as session:
            session.add(pago)
            session.commit()
            session.refresh(pago)
            
            #query=select(Pago)
            # select * from 
            #return session.exec(query).all()
        
    def crear_inscripcion(self,inscr:Inscripcion):
        engine=connect()
        with Session(engine) as session:
            session.add(inscr)
            session.commit()
            session.refresh(inscr)
            #query=select(Inscripcion)
            # select * from 
            #return session.exec(query).all()
    def crear_historial(self,histo:Historial):
        engine=connect()
        with Session(engine) as session:
            session.add(histo)
            session.commit()
            session.refresh(histo)
            #query=select(Inscripcion)
            # select * from 
            #return session.exec(query).all()


