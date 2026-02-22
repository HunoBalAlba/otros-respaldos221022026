import reflex as rx
from ..backend.backend import State, Player
from ..backend.data_items import teams_dict, position_dict
from ..components.item_badges import item_badge

from ..backend.connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc,and_

from typing import List, Dict
import random
import numpy as np
from reflex.components.radix.themes.base import (
    LiteralAccentColor,
)
from ..backend.data_items_horario import horas_33,matriz_cod_celda_horario_22,matiz_horario,paquetes_con_inscritos,paquetes_con_horario_laboratorio,diccionario_laboratorios,paquetes_con_horario,paquetes_con_horario_color,lista_colores

from ..model.detalle_curso_model import DetalleCurso
from ..model.curso_model import Curso
from ..model.instructor_model import Instructor
from ..model.usuario_model import Usuario
from ..model.person_model import Persona
from ..model.paquete_model import Paquete
from ..model.laboratorio_model import Laboratorio
from ..model.costo_model import Costo

chip_props = {
    #"radius": "full",
    "radius": "large",
    "variant": "surface",
    "size": "3",
    "cursor": "pointer",
    "style": {"_hover": {"opacity": 0.75}},
}

class BasicChipsState(rx.State):

    nro_laboratorios_disponibles:int=0
    nro_paralelos_sin_horario:int=0
    nro_paralelos_con_horario:int=0

    lista_cursos_vigentes_db:list[DetalleCurso]=[]

    selected_items: list[str] = []#matriz_cod_celda_horario[0][:0]
    #cursos_horario:Dict[str, List]=(cursos_com_horario)
    lista_aux:list[str]=[]

    horas:list[str]=horas_33
    matriz_cod_celda_horario:list[list[str]]=matriz_cod_celda_horario_22

    matriz_hora_dia:Dict[str,List]=(matiz_horario)

    paquete_horario_iscritos_dic:Dict[str,str]=(paquetes_con_inscritos)
    paquete_horario_laboratorio_dic:Dict[str,str]=(paquetes_con_horario_laboratorio) #{"Python I - Lic. Juan Gabriel Rios - A":"Lasin I"}


    dic_laboratorios_ocupados:Dict[str,List]=(diccionario_laboratorios)######################
    paquete_horario_dict:Dict[str,List]=(paquetes_con_horario)
    paquete_horario_color_dict:Dict[str,str]=(paquetes_con_horario_color)

    dic_id_curso_con_llaves_paquete_instructor:Dict[str,int]={"Word I - Lic Juan Lopez - A":1}
    dic_id_curso_con_llaves_laboratorio:Dict[str,int]={"Lasin I":1}
    
    

    lista_laboratorios_obj:list[Laboratorio]=[]

    value_laboratorio: str = "..."
    lista_laboratorios:list[str]=["...","Lasin I", "Lasin II", "P5-A2"]
    value_paquete_istructor: str = "..."
    lista_paquete_instructor:list[str]=["...","Word I - Lic Juan Lopez - A", "Msql Php - lic. Roberto Blanco - A"]

    value_cursos_con_horario:str="..."
    #lista_cursos_con_horarios:list[str]=["...","Python I - Lic. Juan Gabriel Rios - A"]
    lista_cursos_con_horarios:list[str]=["..."]

    

    #value_paqute:str=""
    #lista_paquetes:list[str]=[]

    def cargar_Cursos_vigentes_db_a_la_lista(self) :
        engine=connect()
        with Session(engine) as session:


            #print("2222222  e ede datos  solo estudiantes desde la bse de datos")
            # query = select(Curso,Instructor,Usuario,Persona,Paquete,Laboratorio,Costo).where(and_(
            #     Curso.estado=="En Curso"
            #     ,Instructor.usuario_id==Usuario.id
            #     ,Persona.id==Usuario.persona_id
            #     ,Curso.paquete_id==Paquete.id
            #     ,Curso.laboratorio_id==Laboratorio.id
            #     ,Curso.costo_id==Costo.id))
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
            #self.users.clear()
            #if tipo_usuario!="Tutor":

            # print("\n\n\n\n              person_usuarios_ss ")
            # print(person_usuarios_ss)
            # print("\n\n\n\n")

            #for cur,ii,uu,per in person_usuarios_ss:
            for cur,ii,uu,per,paq,lab,cost in person_usuarios_ss:
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #print(ee)
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #self.users.append(P)
                    #print("............................................................")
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
            print(len(self.lista_cursos_vigentes_db))
        #self.reset_atributos(),
    def preparar_para_asignar_horario_a_los_cursos_vigentes(self):
        
        
        self.cargar_Cursos_vigentes_db_a_la_lista()
        self.lista_laboratorios_obj=seleccionar_laboratorios()

        self.lista_laboratorios.clear()
        self.dic_laboratorios_ocupados.clear()

        self.dic_id_curso_con_llaves_laboratorio.clear()

        self.lista_laboratorios.append("...")
        for a in self.lista_laboratorios_obj:
            #lista:List[str]=[]
            self.dic_id_curso_con_llaves_laboratorio.update({f"{a.nombre}":a.id})
            
            self.dic_laboratorios_ocupados.update({f"{a.nombre}":[]})
            self.lista_laboratorios.append(f"{a.nombre}")

        # self.lista_paquetes_obj=seleccionar_paquetes()
        self.paquete_horario_laboratorio_dic.clear()
        #self.paquete_horario_laboratorio_dic.update()

        self.dic_id_curso_con_llaves_paquete_instructor.clear()
        
        
        self.paquete_horario_dict.clear()
        self.paquete_horario_color_dict.clear()

        self.lista_paquete_instructor.clear()
        self.lista_paquete_instructor.append("...")

        self.lista_cursos_con_horarios.clear()
        self.lista_cursos_con_horarios.append("...")
        for a in self.lista_cursos_vigentes_db:
            #lista:List[str]=[]
            self.paquete_horario_laboratorio_dic.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":a.nombre})
            self.dic_id_curso_con_llaves_paquete_instructor.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":a.id})
            if a.horario=="":
                self.paquete_horario_color_dict.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":np.random.choice(lista_colores)})
                self.paquete_horario_dict.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":[]})
                self.lista_paquete_instructor.append(f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}")
            else:
                self.lista_cursos_con_horarios.append(f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}")
                #lista_horario_curso=a.horario.split("-")
                print(" separando el horaio ....")
                print(a.horario.split("-"))
                self.dic_laboratorios_ocupados[a.nombre].extend(a.horario.split("-"))
                self.paquete_horario_color_dict.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":np.random.choice(lista_colores)})
                self.paquete_horario_dict.update({f"{a.titulo} - {a.nombre_i} {a.paterno} {a.materno} - {a.paralelo}":a.horario.split("-")})

                # print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
                # print("lista_cursos_con_horarios")
                # print(self.lista_cursos_con_horarios)

                # print("self.dic_laboratorios_ocupados")
                # print(self.dic_laboratorios_ocupados)

                # print("self.paquete_horario_color_dict")
                # print(self.paquete_horario_color_dict)

                # print("self.paquete_horario_dict")
                # print(self.paquete_horario_dict)

                # print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
        self.nro_laboratorios_disponibles=len(self.lista_laboratorios)-1
        self.nro_paralelos_sin_horario=len(self.lista_paquete_instructor)-1
        self.nro_paralelos_con_horario=len(self.lista_cursos_con_horarios)-1

    #def cargar_todos_los_laboratorios_registrados(self):


    def quitar_paralelo_de_horario(self,value:str):
        if value!="...":
            # print("---------------------------------------------")
            # print(" elf.paquete_horario_dict[value]")
            # print(self.paquete_horario_dict[value])
            # print("---------------------------------------------\n\n")

            # print(self.dic_laboratorios_ocupados[self.paquete_horario_laboratorio_dic[value]])
            # print("self.dic_laboratorios_ocupados[self.paquete_horario_laboratorio_dic[value]].remove(a)")
            
            for a in self.paquete_horario_dict[value]:
                #print(self.dic_laboratorios_ocupados[self.paquete_horario_laboratorio_dic[value]].remove(a))
                self.dic_laboratorios_ocupados[self.paquete_horario_laboratorio_dic[value]].remove(a)

            quitar_horario_curso_en_db(id_curso=self.dic_id_curso_con_llaves_paquete_instructor[value])
            # print("---------------------- diccionario de laboratorios    despues de quitar ... ----------------------------------")
            # print(self.dic_laboratorios_ocupados)

            self.paquete_horario_dict.pop(value)
            self.paquete_horario_color_dict.pop(value)

            self.lista_paquete_instructor.append(value)
            self.lista_cursos_con_horarios.remove(value)



            self.setvar("value_cursos_con_horario","...")
            return rx.redirect("/")

    def change_value_cursos_con_horario(self, value: str):
        """Change the select value var."""
        #self.selected_items.clear()
        self.value_cursos_con_horario = value

    def obtener_nombre_paquete(self,a:str):
        lista_a=a.split("-")
        return lista_a[0]
    def obtener_nombre_laboratorio(self,a:str):
        lista_a=a.split("-")
        return lista_a[1]
    def si_existe_item_en_lista(self, llave:str,item:str):
        return self.paquete_horario_dict[llave].contains(item)

    def change_value_laboratorio(self, value: str):
        """Change the select value var."""
        self.selected_items.clear()
        self.value_laboratorio = value

    def change_value_paquete_istructor(self, value: str):
        """Change the select value var."""
        self.selected_items.clear()
        self.value_paquete_istructor = value

    def add_selected(self, item: str):

        if self.value_paquete_istructor!="...":
            if self.value_laboratorio!="...":
                if item in self.dic_laboratorios_ocupados[self.value_laboratorio]:

                    return rx.toast.error(f"Laboratorio {self.value_laboratorio} ocupado!")
                llave_dic=f"{self.value_paquete_istructor}"
                for a in self.paquete_horario_dict.keys():
                    if a == llave_dic:
                        if item in self.paquete_horario_dict[a]:
                            return rx.toast.error("Error!3333")

                self.selected_items.append(item)
            else: return rx.toast.error("Elija un laboratorio para continuar!")
        else: return rx.toast.error("Elija un Paquete para continuar!")

    def remove_selected(self, item: str):
        self.selected_items.remove(item)

    # def add_all_selected(self):
    #     self.selected_items = list(matriz_cod_celda_horario)

    def clear_selected(self):
        self.selected_items.clear()

    # def random_selected(self):
    #     self.selected_items = random.sample(
    #         matriz_cod_celda_horario, k=random.randint(1, len(matriz_cod_celda_horario))
    #     )

    def quitar_paquet_horario(self, llave_cad:str):
        self.paquete_horario_dict.pop(llave_cad)
        self.paquete_horario_color_dict.pop(llave_cad)

    def verificar_en_el_horario(self,item:str):
        # print(self.cursos_horario)
        # print(len(self.cursos_horario.get(item)))
        #return item in self.cursos_horario.keys() and len(self.cursos_horario.get(item))>0
        return item
    def guradar_horario(self):

        llave_dic=f"{self.value_paquete_istructor}"
        print("llave dic : ",llave_dic)
        if llave_dic!="..." and self.value_laboratorio!="...":
            if len(self.selected_items)>0:
                lista_cod=[]
                listt_c=[]
                for a in self.selected_items:
                    listt_c.append(a)
                    lista_cod.append(a)
                #lista_cod.append(self.value_laboratorio)
                self.paquete_horario_laboratorio_dic.update({llave_dic:self.value_laboratorio})
                self.paquete_horario_dict.update({llave_dic:lista_cod})

                print("self.paquete_horario_dict       ++++++++++++++++")
                print(self.paquete_horario_dict)
                print()
                self.paquete_horario_color_dict.update({llave_dic:np.random.choice(lista_colores)})
                self.paquete_horario_iscritos_dic.update({llave_dic:"0"})
                

                self.lista_cursos_con_horarios.append(llave_dic)
                self.lista_paquete_instructor.remove(llave_dic)

                self.dic_laboratorios_ocupados[self.value_laboratorio].extend(lista_cod)
                
                cad_horario=str(self.selected_items[0])
                listt_c.remove(self.selected_items[0])
                for itemm in listt_c:
                    cad_horario=cad_horario+"-"+itemm
                
                self.selected_items.clear()
                guardar_horario_curso_en_db(id_curso=self.dic_id_curso_con_llaves_paquete_instructor[llave_dic],horario=cad_horario,id_laboratorio=self.dic_id_curso_con_llaves_laboratorio[self.value_laboratorio])
                # print("---------------------- diccionario de laboratorios ----------------------------------")
                # print(self.dic_laboratorios_ocupados)
                self.setvar("value_paquete_istructor","...")
                self.setvar("value_laboratorio","...")

                #######reditect
                return rx.redirect("/")
                
            else:
                return rx.toast.warning("Elija un Horario!")
def quitar_horario_curso_en_db(id_curso:int):
    print("----------------------          guardar_horario_curso_en_db             ----------------------------------")
            
    print("se ha quitado de base de datos :")
    print("id_curso: ",id_curso)

    #def update_users(persona:Persona,usuario:Usuario,id_log:int,ci_:str):
    engine=connect()
    with Session(engine) as session:
            statement = select(Curso).where(Curso.id==id_curso)  
            results = session.exec(statement)  
            cc = results.one()  
            print("curso 1:", cc)  

            cc.horario=""
            
            session.add(cc)  
            session.commit()  
            session.refresh(cc)  

def guardar_horario_curso_en_db(id_curso:int,horario:str,id_laboratorio:int):
    print("----------------------          guardar_horario_curso_en_db             ----------------------------------")
            
    print("se ha guradado :")
    print("id_curso: ",id_curso)
    print("horario: ",horario)
    print("idlaboratorio: ",id_laboratorio)
    #def update_users(persona:Persona,usuario:Usuario,id_log:int,ci_:str):
    engine=connect()
    with Session(engine) as session:
            statement = select(Curso).where(Curso.id==id_curso)  
            results = session.exec(statement)  
            cc = results.one()  
            print("curso 1:", cc)  

            cc.horario=horario
            cc.laboratorio_id=id_laboratorio
            
            session.add(cc)  
            session.commit()  
            session.refresh(cc)  
           

def verificar_si_codigo_esta_en_lista(item:str, llavee:str):
        lista_a=BasicChipsState.paquete_horario_dict[llavee]
        #print("lista de ...",lista_a)
        for x in lista_a:
            if x==item:
                return True
        return False

def card_uno_horario()->rx.Component:
    return rx.card(
        rx.flex(
            rx.flex(
                        boton_guardar_asignacion_horario(),
                        spacing="2",
                        direction="row",
                        justify = "end",
                        align="center",
                    ),
            rx.heading("Laboratorio:",size='2'),
            seleccionar_laboratorio(),

            rx.heading("Paquete e Instructor:",size='2'),
            seleccionar_paquete_instructor(),

            #width="100%",
            direction="column",
            spacing="2",

        ),

    )

def card_dos_horario()->rx.Component:
    return rx.card(
        rx.flex(
            rx.heading("Cursos Con Horarios Asignados:",size='2'),
            cursos_con_horarios(),
            quitar_curso_de_horario(),

            #width="100%",
        direction="column",
        spacing="2",
        ),

    )

def seleccionar_laboratorio():
    return rx.flex(
                        rx.select(
                            BasicChipsState.lista_laboratorios,

                            value=BasicChipsState.value_laboratorio,
                            default_value="...",
                            on_change=BasicChipsState.change_value_laboratorio,
                            width="70%",
                        ),
                        rx.badge(BasicChipsState.value_laboratorio),
                        spacing="1",

                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),



def seleccionar_paquete_instructor():
    return rx.flex(
                        rx.select(
                            BasicChipsState.lista_paquete_instructor,
                            default_value="...",
                            value=BasicChipsState.value_paquete_istructor,
                            on_change=BasicChipsState.change_value_paquete_istructor,
                            width="70%",
                        ),
                        rx.badge(BasicChipsState.value_paquete_istructor),
                        spacing="1",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),


def action_button(
    icon: str,
    label: str,
    on_click: callable,
    color_scheme: LiteralAccentColor,
) -> rx.Component:
    return rx.button(
        rx.icon(icon, size=16),
        label,
        variant="soft",
        size="2",
        on_click=on_click,
        color_scheme=color_scheme,
        cursor="pointer",
    )


def selected_item_chip(item: str) -> rx.Component:

    list_cod=BasicChipsState.matriz_hora_dia[item]

    return rx.badge(
        #item,
        rx.box(
                    rx.heading(f"{list_cod[1]}",size='2'),
                    rx.text(
                        f"{list_cod[0]}",size='1'
                    ),
                ),

        rx.icon("circle-x", size=18),
        color_scheme="green",

        **chip_props,
        on_click=BasicChipsState.remove_selected(item),
    )

def _badge(text: str, color_scheme: LiteralAccentColor) -> rx.Component:
    return rx.badge(
        text, color_scheme=color_scheme, radius="large", variant="surface", size="3"
    )
def card_paquete_de_horario(llave:str)->rx.Component:
    paquete=llave.split("-")[0]
    instructor=llave.split("-")[1]
    paralelo=llave.split("-")[2]
    laboratorio=BasicChipsState.paquete_horario_laboratorio_dic[llave]
    #inscritos=BasicChipsState.paquete_horario_iscritos_dic[llave]
    return rx.badge(
            rx.box(
                rx.hstack(
                    #rx.avatar(fallback=f"{inscritos}", radius="full"),
                    rx.box(
                        rx.heading(paquete,size='1'),
                        rx.text(instructor,size='1'),
                        rx.text(f"{paralelo} - {laboratorio}",size='1'),
                    ),
                    align="center"
                ),


            ),
            #f"{paquete}  {laboratorio}",
            color_scheme=BasicChipsState.paquete_horario_color_dict[llave]
    ),
def card_paquete_de_horario_panel(llave:str)->rx.Component:
    paquete=llave.split("-")[0]
    instructor=llave.split("-")[1]
    paralelo=llave.split("-")[2]
    laboratorio=BasicChipsState.paquete_horario_laboratorio_dic[llave]
    inscritos=BasicChipsState.paquete_horario_iscritos_dic[llave]
    return rx.badge(
            rx.box(
                rx.hstack(
                    rx.avatar(fallback=f"{inscritos}", radius="full"),
                    rx.box(
                        rx.heading(paquete,size='1'),
                        rx.text(instructor,size='1'),
                        rx.text(f"{paralelo} - {laboratorio}",size='1'),
                    ),
                    align="center"
                ),
                

            ),
            #f"{paquete}  {laboratorio}",
            color_scheme=BasicChipsState.paquete_horario_color_dict[llave]
    ),
def separar_text_paquete_instructor(cad:str)->rx.Component:
    paquete=cad.split("-")[0]
    instructor=cad.split("-")[1]
    return rx.box(
        rx.text(paquete,size='1'),
        rx.text(instructor,size='1')
    )
def unselected_item_chip_panel(item: str) -> rx.Component:
    
    return rx.flex(
                
        # Unselected Items
        rx.vstack(
            rx.foreach(
                BasicChipsState.paquete_horario_dict.keys(),
                lambda llave:
                rx.cond(
                        BasicChipsState.paquete_horario_dict[llave].contains(item),
                        rx.box(
                            card_paquete_de_horario_panel(llave),
                        ),
                        
                        rx.fragment(),
                    ),
                
            ),
            
        ),
        spacing="1",
        direction="column",
    )


def unselected_item_chip(item: str) -> rx.Component:

    return rx.flex(
        rx.cond(
            True,###### cambiar si se trata de un usuario
            rx.vstack(
                rx.cond(
                    BasicChipsState.selected_items.contains(item),
                    #rx.fragment(),
                    rx.badge(
                        rx.box(
                            rx.heading(f"{BasicChipsState.value_laboratorio}",size='1'),
                            separar_text_paquete_instructor(BasicChipsState.value_paquete_istructor),
                        ),

                        rx.icon("circle-x", size=18),
                        color_scheme="green",
                        **chip_props,

                        on_click=BasicChipsState.remove_selected(item),
                        #radius="large",
                    ),
                    rx.badge(
                        "",
                        #item,
                        rx.icon("circle-plus", size=18),
                        color_scheme="gray",
                        **chip_props,
                        on_click=BasicChipsState.add_selected(item),
                    ),
                ),

                rx.divider(),
            ),
        ),

        rx.vstack(
            rx.foreach(
                BasicChipsState.paquete_horario_dict.keys(),
                lambda llave:
                rx.cond(
                        BasicChipsState.paquete_horario_dict[llave].contains(item),
                        rx.box(
                            card_paquete_de_horario(llave),
                        ),

                        rx.fragment(),
                    ),

            ),

        ),
        spacing="1",
        direction="column",
    )


###########################################################################################################################


def boton_guardar_asignacion_horario()->rx.Component:
    return rx.cond(
            (BasicChipsState.value_paquete_istructor=="...") |  (BasicChipsState.value_laboratorio=="..."),
            rx.fragment(),
            rx.box(
                rx.button(
                    "Guardar Horario",
                    on_click=BasicChipsState.guradar_horario(),
                ),
            ),

        ),

def boton_quitar_paquete_del_horario():
    return rx.alert_dialog.root(
    rx.alert_dialog.trigger(
        rx.button("Revoke access", color_scheme="red"),
    ),
    rx.alert_dialog.content(
        rx.alert_dialog.title("Revoke access"),
        rx.alert_dialog.description(
            "Are you sure? This application will no longer be accessible and any existing sessions will be expired.",
            size="2",
        ),
        rx.flex(
            rx.alert_dialog.cancel(
                rx.button(
                    "Cancel",
                    variant="soft",
                    color_scheme="gray",
                ),
            ),
            rx.alert_dialog.action(
                rx.button(
                    "Revoke access",
                    color_scheme="red",
                    variant="solid",
                ),
            ),
            spacing="3",
            margin_top="16px",
            justify="end",
        ),
        style={"max_width": 450},
    ),
)


def _header_cell(text: str, icon: str) -> rx.Component:
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            #spacing="2",
            spacing="2",
        ),
    )


def _show_player(horass: str, index: int) -> rx.Component:
    bg_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 1),
        rx.color("accent", 2),
    )
    hover_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 3),
        rx.color("accent", 3),
    )
    return rx.table.row(
        rx.table.row_header_cell(horass),
        rx.foreach(
            BasicChipsState.matriz_cod_celda_horario[index],
                            #matiz_horario
            #lambda x: rx.table.cell(unselected_item_chip(x)),
            lambda x: rx.table.cell(unselected_item_chip(x)),
        ),

        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )

def alert_quitar_curso_horario(value:str)->rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.trigger(
            rx.button("Quitar del Horario"),
        ),
        rx.alert_dialog.content(
            rx.alert_dialog.title("Quitar del Horario"),
            rx.alert_dialog.description(
                rx.box(
                    rx.text(f"Está seguro de quitar del horario a :"),
                    rx.badge(value, color_scheme="red"),
                ),

                size="2",
            ),
            rx.flex(
                rx.alert_dialog.cancel(
                    rx.button(
                        "Cancelar",
                        variant="soft",
                        color_scheme="gray",
                    ),
                ),
                rx.alert_dialog.action(
                    rx.button(
                        #rx.badge(f"Quitar del horario"),
                        "Quitar del horario",
                        color_scheme="red",
                        variant="solid",
                        on_click=BasicChipsState.quitar_paralelo_de_horario(value),
                    ),
                ),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
            style={"max_width": 450},
        ),
    )

def cursos_con_horarios()->rx.Component:
    return rx.flex(
                        rx.select(
                            BasicChipsState.lista_cursos_con_horarios,
                            value=BasicChipsState.value_cursos_con_horario,
                            default_value="...",
                            on_change=BasicChipsState.change_value_cursos_con_horario,
                            width="70%",
                        ),
                        rx.badge(BasicChipsState.value_cursos_con_horario),
                        #rx.button("quitar de horario"),
                        spacing="3",

                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],


    )
def quitar_curso_de_horario()->rx.Component:
    return rx.center(
        rx.cond(
            BasicChipsState.value_cursos_con_horario=="...",
            rx.fragment(),
            rx.box(alert_quitar_curso_horario(BasicChipsState.value_cursos_con_horario),),

        ),
    )
def mostrar_horas_seleccionados()->rx.Component:
    return rx.vstack(
        rx.flex(
            rx.hstack(
                rx.icon("lightbulb", size=20),
                rx.heading(
                    ""
                    + f" ({BasicChipsState.selected_items.length()}) horas Seleccionadas",
                    size="4",
                ),
                spacing="1",
                align="center",
                width="100%",
                justify_content=["end", "start"],
            ),
            rx.hstack(

                action_button(
                    "trash",
                    "Clear All",
                    BasicChipsState.clear_selected,
                    "tomato",
                ),

                spacing="2",
                justify="end",
                width="100%",
            ),
            justify="between",
            flex_direction=["column", "row"],
            align="center",
            spacing="2",
            margin_bottom="10px",
            width="100%",
        ),

        # Selected Items
        rx.flex(
            rx.foreach(
                BasicChipsState.selected_items,
                selected_item_chip,
            ),
            wrap="wrap",
            spacing="2",
            justify_content="start",
        ),
        #rx.divider(),
    )

def main_table_horario() -> rx.Component:
    return rx.fragment(
        #rx.flex(

        #rx.scroll_area(
        #rx.fragment(
            #rx.flex(
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            _header_cell("Hora", "square-user-round"),
                            _header_cell("Lunes", "shield-half"),
                            _header_cell("Martes", "hash"),
                            _header_cell("Miercoles", "person-standing"),
                            _header_cell("Jueves", "user"),
                            _header_cell("viernes", "ruler"),
                            _header_cell("Sábado", "weight"),

                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            BasicChipsState.horas,
                            lambda x, index: _show_player(x, index),
                        )
                    ),
                    # variant="surface",
                    # size="0",
                    #size="3",
                    #width="100%",
                    variant="surface",
                    size="3",
                    width="100%",
                ),
            #     justify="end",
            # align="center",
            # spacing="3",
            # wrap="wrap",
            # width="100%",
            # padding_bottom="1em",

            # ),
            #     type="always",
            #     scrollbars="both",
            # style={"height": "50vh","width": "100vh"},
        ),
                    #     padding="8px",
                    #     spacing="4",
                    #     #width= 400,
                    #     #width= "50%",
                    #     style={"width": 500},
                    #     #as_child=True,
                    # ),
                #     type="always",
                #     scrollbars="both",
                #     # #scrollbars="vertical",
                    # height= "10vh",
                    # width= "100vh",
                #     # #as_child=True,
                #     #width="50%",

                # ),
        #spacing='1'
        #),
        #_pagination_view(),
        #width="100%",

    #     type="always",
    #                 scrollbars="both",
    #                 # #scrollbars="vertical",
    #                 # #height= 450,
    #                 # #height= "50%"
    #                 # #as_child=True,
    #                 #width="50%",
    #                 #style={"height": 350,"width": 700},
    #     style={"height": "50vh","width": "100vh"},
    # )
def seleccionar_laboratorios():
     engine=connect()
     with Session(engine) as session:
          query=select(Laboratorio)
          # select * from
          return session.exec(query).all()

def seleccionar_paquetes():
     engine=connect()
     with Session(engine) as session:
          query=select(Paquete)
          # select * from
          return session.exec(query).all()
     

     ################################################################  horario de anel principal


def _show_player_panel(horass: str, index: int) -> rx.Component:
    bg_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 1),
        rx.color("accent", 2),
    )
    hover_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 3),
        rx.color("accent", 3),
    )
    return rx.table.row(
        rx.table.row_header_cell(horass),
        rx.foreach(
            BasicChipsState.matriz_cod_celda_horario[index],
            
            lambda x: rx.table.cell(unselected_item_chip_panel(x)),
        ),
       
        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )



def main_table_panel() -> rx.Component:
    return rx.fragment(
        
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    _header_cell("Hora", "square-user-round"),
                    _header_cell("Lunes", "shield-half"),
                    _header_cell("Martes", "hash"),
                    _header_cell("Miercoles", "person-standing"),
                    _header_cell("Jueves", "user"),
                    _header_cell("viernes", "ruler"),
                    _header_cell("Sábado", "weight"),
                    # _header_cell("College", "graduation-cap"),
                    # _header_cell("Salary", "dollar-sign"),
                ),
            ),
            rx.table.body(
                rx.foreach(
                    BasicChipsState.horas,
                    lambda x, index: _show_player_panel(x, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        #_pagination_view(),
    )
