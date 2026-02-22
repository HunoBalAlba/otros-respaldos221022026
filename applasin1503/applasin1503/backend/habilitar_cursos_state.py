import reflex as rx
#from .player import Player
#from ..model.p_u_model import DetalleInstructor

from ..model.usuario_model import Usuario
from ..model.person_model import Persona
from ..model.detalle_instructor_model import DetalleInstructor
from ..model.registrar_p_a_model import Registro
from ..model.curso_model import Curso

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc,and_

from datetime import date
from datetime import datetime

#from .data_items import all_items
#import pandas as pd
import numpy as np
from typing import List, Dict

#nba_csv = "nbastats.csv"
from ..model.paquete_model import Paquete
from ..model.horario_model import Horario
from ..model.costo_model import Costo
from ..model.laboratorio_model import Laboratorio

from ..model.instructor_model import Instructor
import asyncio

class HabilitarCursoState(rx.State):
    """The app state."""
    
    mes_apertura:str=""
    search_value: str = ""

    lista_docentes:list[DetalleInstructor]=[] ##cambiar por delalle de  docentes

    lista_paquetes:List[Paquete] = []
    lista_horario:List[Horario]=[]
    lista_costo:List[Costo]=[]
    lista_laboratorios:List[Laboratorio]=[]

    lista_paquetes_str:List[str] = []
    paquete_value:str=""
    lista_horario_str:List[str]=[]
    horario_value:str=""
    lista_costo_str:List[str]=[]
    costo_value:str=""
    lista_laboratorios_str:List[str]=[]
    laboratorio_value:str=""

    duracion_list:List[str]=["Una Semana","Dos Semanas","Cuatro Semanas","Cinco Semanas"]
    duracion_value:str=""

    modalidad_list:List[str]=["Presencial","Semipresencial","Virtual"]
    modalidad_value:str=""

    cursos_actuales_del_docente:List[str]=["Oracle - A"]

    lista_paralelos_disponibles:List[str]=["A","B","C","D"]
    paralelo_value:str=""

    nombre_completo:str=""

    persona_id:int=-1
    id_admin:int=-1
    
    nombre:str=""
    paterno:str=""
    materno:str=""
    ci:str=""
    tipo_u:str=""
    fecha_inicio_curso:str=""
        ######################
    instructor_id:int
    paquete_id:int    
    #fecha_inicio:str=""
    duracion:str
    horario_id:int

    laboratorio_id:int
    costo_id:int

    modalidad:str
    descripcion:str=""
        #################
    loader: bool=False
    error=False
    error_save_user=True

    instructor_selecionado:bool=False
    def reset_de_atributos(self):
        self.setvar("tipo_u", "")
        self.setvar("ci", "")
        self.setvar("nombre", "")
        self.setvar("paterno", "")
        self.setvar("materno", "")
        #self.cursos_actuales_del_docente.clear()

        self.setvar("paralelo_value", "")
        self.setvar("paquete_value", "")

        self.setvar("fecha_inicio_curso", "")
        
        self.setvar("duracion_value","")

        self.setvar("costo_value","")
        self.setvar("modalidad_value","")
        
        #self.list_p_u_creado.clear()
    @rx.var
    def validar_campos_entrada(self)->bool:
    
        return  (
            not self.nombre_completo!="" 
            or not self.paralelo_value!=""

            or not self.paquete_value!=""
            or not self.fecha_inicio_curso!=""
            
            or not self.duracion_value!=""
            or not self.costo_value!=""
            or not self.modalidad_value!=""
            
        )

    async def handlenotify(self):
        async with self:
            await asyncio.sleep(10)
            self.error=''
    
    def cargar_docentes_por_serch_value(self, search_valuee:str):
         self.search_value=search_valuee
         
         
    def obtener_paquete_id(self):
        try:
             
            if self.paquete_value!="":
                print("333333333333333333333333333333333333333                          paquete value: ",self.paquete_value)
                lista_cad=self.paquete_value.split(" - ")
                #{a.titulo}-{a.nivel}
                titulo=lista_cad[0]
                nivel=lista_cad[1]
                lista_paquetes=seleccionar_paquete_por_parametros(titulo_cad=titulo,nivel_cad=nivel)
                if len (lista_paquetes)!=0:
                    for a in lista_paquetes:
                        self.paquete_id=a.id
                print(f"tutulo: {titulo}  nnivel: {nivel}   id_paquete: {self.paquete_id}")
        except BaseException as be:
                    print(" error al obtener_paquete_id",be.args)
    # def obtener_horario_id(self):
    #     try:
             
    #         if self.horario_value!="":
    #             print("4444444444444444444444444444444                          ")
    #             lista_cad=self.horario_value.split(" - ")
    #             #(f"{a.hora_inicio}-{a.hora_final}-{a.dias}")
    #             hora_inicio=lista_cad[0]
    #             hora_final=lista_cad[1]
    #             dias=lista_cad[2]
    #             lista_=seleccionar_horario_por_parametros(hora_ini_cad=hora_inicio,hora_fin_cad=hora_final,dias_cad=dias)
    #             if len (lista_)!=0:
    #                 for a in lista_:
    #                     self.horario_id=a.id
    #             print(f"hora ini: {hora_inicio}  hhora fin: {hora_final}   dias: {dias}   id_horario: {self.horario_id}")
    #     except BaseException as be:
    #                 print(" error al obtener_horario_id",be.args)
    
    # def obtener_laboratorio_id(self):
    #     try:
             
    #         if self.laboratorio_value!="":
    #             print("5555555555555555555555555555555555555555555   55")
    #             lista_cad=self.laboratorio_value.split(" - ")
    #             #{a.cupo}-{a.nombre}-{a.direccion}"
    #             #cupo=lista_cad[0]
    #             nombre=lista_cad[0]
    #             direccion=lista_cad[1]
    #             lista_=seleccionar_laboratorio_por_parametros(nombre_cad=nombre,direccion_cad=direccion)
    #             if len (lista_)!=0:
    #                 for a in lista_:
    #                     self.laboratorio_id=a.id
    #             print(f"  nombre: {nombre}   direccion: {direccion}   id_laboratorio: {self.laboratorio_id}")
    #     except BaseException as be:
    #                 print(" error al obtener_laboratorio_id",be.args)
    def obtener_costo_id(self):
        try:
             
            if self.costo_value!="":
                print("66666666666666666666666666666666   6")
                lista_cad=self.costo_value.split(" - ")
                #(f"{a.moneda}-{a.monto}-{a.descripcion}")
                lista_cost=lista_cad[0].split(" ")
                moneda=lista_cost[0]
                monto=lista_cost[1]
                descripcion=lista_cad[1]
                lista_=seleccionar_costo_por_parametros(moneda_cad=moneda,monto_cad=monto,descripcion_cad=descripcion)
                if len (lista_)!=0:
                    for a in lista_:
                        self.costo_id=a.id
                print(f" moneda: {moneda}  monto: {monto}   descripcion: {descripcion}   id_costo: {self.costo_id}")
        except BaseException as be:
                    print(" error al obtener_costo_id",be.args)
         
    def cambiar_nombre(self,insctructor_id,id_admin,nombre,paterno,materno,ci,tipo_u):
        self.setvar("instructor_selecionado",True)
        print("id instructor: ", insctructor_id)
        print(" id admin: ", id_admin)
        #print(" id Usuario: ", usuario_id)
        self.instructor_id=insctructor_id
        #self.instructor_id=select_instructor_by_id_usuario(id_u=usuario_id)
        #lista_usuarios=select_instructor_by_id_usuario(id_u=self.persona_id)
        #for b in lista_usuarios:
        #    self.instructor_id=b.id
        #self.instructor_id=persona_id
        print("id instructor: ", self.instructor_id)
        self.id_admin=id_admin
        self.nombre=nombre
        self.paterno=paterno
        self.materno=materno
        self.ci=ci
        self.tipo_u=tipo_u
        self.nombre_completo=nombre+" "+paterno+" "+materno
        
        self.search_value=self.nombre_completo

        print("nombre completo: ", self.nombre_completo)


    def verifiacar_si_son_iguales(self):
         print("Son igualesssssssssssssss  ",self.search_value,"    ===    ",self.nombre_completo)
         return self.search_value==self.nombre_completo
    @rx.event(background=True)
    async def create_new_curso_del_mes(self,id_login_admin:int):#create_new_curso_del_mes(self,data:dict):

        async with self:
            try:
                
                #self.reset_de_atributos()
                #self.reset_de_atributos()
                fecha_actual = datetime.now()
                print("fecha accct:::::     ",fecha_actual)
                print(" fecha cad      :.   ",str(fecha_actual))
                ########
                self.obtener_paquete_id()
                #self.obtener_horario_id()
                #self.obtener_laboratorio_id()
                self.obtener_costo_id()
                ###  completar con la obtencion de los paralelos que el docente ya estaá tomando 

                print(f" id_docente: {self.instructor_id} nombre: {self.nombre_completo}  tipo: {self.tipo_u}")
                
                print(f"Fecha de inicio del curso: {self.fecha_inicio_curso} ")

                print(f"duracion del curso:{self.duracion_value}")

                print(f"Modalidad: {self.modalidad_value} ")

                print(f"descripcion: {self.descripcion}")
                #costo_save=Curso(password=data['ci'],username=data['ci'],email=data['email'],tipo_u=data['tipo_u'],celular=data['celular'],persona_id=id_p)  
                
                #Usuarios=create_user(user_save)
                #self.list_p_u_creado.clear()
                
                curso_nuevo=Curso(instructor_id=self.instructor_id
                                  ,paralelo=self.paralelo_value
                                  ,paquete_id=self.paquete_id

                                  ,fecha_inicio=self.fecha_inicio_curso
                                  ,duracion=self.duracion_value

                                  
                                  ,costo_id=self.costo_id
                                  ,modalidad=self.modalidad_value
                                  ,descripcion=self.descripcion

                                  ,laboratorio_id=1
                                  ,horario=""
                                  ,estado="En Curso"
                                  )
                cad_curso=self.paquete_value+" - "+self.nombre_completo+" - "+self.paralelo_value
                create_un_nuevo_curso(curso_nuevo)
                
                self.reset_de_atributos()   
               
                #return rx.redirect("/")
                return rx.toast.success(f"Se ha creado el curso {cad_curso} Con Éxito!")
                
                
            except BaseException as be:
                    self.error_save_user=True
                    print(" zzzzzzzzz    error de habilitar curso",be.args)
                    self.error=be.args
                    rx.toast.error(f"Error al crear el Curso {self.paralelo_value}!")
            #finally:
                #TableStateUsers.load_entries(TableStateUsers.tipo_user)
        await self.handlenotify()

    # @rx.var
    # def getListaEstudiantes(self) -> int:
    #     return self.lista_docentes

    @rx.var(cache=True)
    def filtered_sorted_items(self) -> List[DetalleInstructor]:
        items = self.lista_docentes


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

    #@rx.var(cache=True, initial_value=[])
    #@rx.var
    # def obtener_lista_docentes_rrrr(self) -> list[DetalleInstructor]:

    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("ccargar de la bas ede              datos obtener_lista_docentes ")
    #         query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Docente")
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
    #         self.lista_docentes.clear()
    #         #self.users.clear()
    #         #if tipo_usuario!="Tutor":
    #         for P, U in person_usuarios_ss:
    #                 #self.users.append(P)
    #                 #print("............................................................")
    #                 PersoUsua=DetalleInstructor(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id,usuario_id=U.id)
    #                 print("*****************************************************************************")
    #                 print(PersoUsua)
    #                 self.lista_docentes.append(PersoUsua)
            
    #         #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            
    #     return  self.lista_docentes

    def preparar_habilitar_cursos(self):
        self.cargar_docentes_a_la_lista()
        self.lista_paquetes=seleccionar_paquetes()
        #self.lista_horario=seleccionar_horarios()
        self.lista_costo=seleccionar_costos()
        self.lista_laboratorios=seleccionar_laboratorios()
       
        self.lista_paquetes_str.clear()
        for a in self.lista_paquetes:
            self.lista_paquetes_str.append(f"{a.titulo} - {a.nivel}")
        # print("__________________________________________________________________________________________________")

        # print(self.lista_paquetes_str)
        # print("__________________________________________________________________________________________________")
        
        # self.lista_horario_str.clear()
        # for a in self.lista_horario:
        #     self.lista_horario_str.append(f"{a.hora_inicio} - {a.hora_final} - {a.dias}")
        
        self.lista_costo_str.clear()
        for a in self.lista_costo:
            self.lista_costo_str.append(f"{a.moneda} {a.monto} - {a.descripcion}")
        
        self.lista_laboratorios_str.clear()
        for a in self.lista_laboratorios:
            self.lista_laboratorios_str.append(f"{a.nombre} - {a.direccion}")

        
        
         
    def cargar_docentes_a_la_lista(self) :
        engine=connect()
        with Session(engine) as session:
            

            #print("2222222  e ede datos  solo estudiantes desde la bse de datos")
            query = select(Persona,Usuario,Instructor).where(and_(Usuario.tipo_u=="Docente",Instructor.usuario_id==Usuario.id,Persona.id==Usuario.persona_id))
            
            person_usuarios_ss = session.exec(query).all()
            self.lista_docentes.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":

            # print("\n\n\n\n              person_usuarios_ss ")
            # print(person_usuarios_ss)
            # print("\n\n\n\n")

            for P, U,ii in person_usuarios_ss:
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #print(ee)
                    #print("\n\n\n\n          cargar_estudiantes_a_la_lista_22")
                    #self.users.append(P)
                    #print("............................................................")
                    PersoUsua=DetalleInstructor(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id
                                                ,id_instructor=ii.id
                                                ,enlace_cv=ii.enlace_cv
                                                ,nro_contrato=ii.nro_contrato
                                                ,usuario_id=ii.usuario_id)
                    #print(PersoUsua)
                    self.lista_docentes.append(PersoUsua)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")
        #self.reset_atributos(),
             
        # engine=connect()
        # with Session(engine) as session:
        
        #     print("cargar  de la base ede datos                     solo docentes     ******************     HabilitarCursoState ")
        #     query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Docente")
            
        #     person_usuarios_ss = session.exec(query).all()
        #     self.lista_docentes.clear()
        #     #self.users.clear()
        #     #if tipo_usuario!="Tutor":
        #     for P, U in person_usuarios_ss:
        #             #self.users.append(P)
        #             #print("............................................................")
        #             PersoUsua=DetalleInstructor(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id,usuario_id=U.id)
        #             #print(PersoUsua)
        #             self.lista_docentes.append(PersoUsua)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

#####################################################          obteniendo lista de ...
def seleccionar_paquetes():
     engine=connect()
     with Session(engine) as session:
          query=select(Paquete)
          # select * from 
          return session.exec(query).all()

# def seleccionar_horarios():
#      engine=connect()
#      with Session(engine) as session:
#           query=select(Horario)
#           # select * from 
#           return session.exec(query).all()
     
def seleccionar_costos():
     engine=connect()
     with Session(engine) as session:
          query=select(Costo)
          # select * from 
          return session.exec(query).all()
     
def seleccionar_laboratorios():
     engine=connect()
     with Session(engine) as session:
          query=select(Laboratorio)
          # select * from 
          return session.exec(query).all()
     
     ######################################################################################
def seleccionar_paquete_por_parametros(titulo_cad:str,nivel_cad:str):
     engine=connect()
     with Session(engine) as session:
          query=select(Paquete).where(and_(titulo_cad==Paquete.titulo, nivel_cad==Paquete.nivel))
          # select * from 
          return session.exec(query).all()
def seleccionar_horario_por_parametros(hora_ini_cad:str,hora_fin_cad:str,dias_cad:str):
     engine=connect()
     with Session(engine) as session:
          query=select(Horario).where(and_(hora_ini_cad==Horario.hora_inicio, hora_fin_cad==Horario.hora_final,dias_cad==Horario.dias))
          # select * from 
          return session.exec(query).all()
def seleccionar_laboratorio_por_parametros(nombre_cad:str,direccion_cad:str):
     engine=connect()
     #{a.cupo}-{a.nombre}-{a.direccion}"
     with Session(engine) as session:
          query=select(Laboratorio).where(and_( nombre_cad==Laboratorio.nombre,direccion_cad==Laboratorio.direccion))
          # select * from 
          return session.exec(query).all()
def seleccionar_costo_por_parametros(moneda_cad:str,monto_cad:str,descripcion_cad:str):
     engine=connect()
     #(f"{a.moneda}-{a.monto}-{a.descripcion}")
     with Session(engine) as session:
          query=select(Costo).where(and_(moneda_cad==Costo.moneda,monto_cad==Costo.monto,descripcion_cad==Costo.descripcion))
          # select * from 
          return session.exec(query).all()
###################

def create_un_nuevo_curso(curso_:Curso):
    engine=connect()
    with Session(engine) as session:
        session.add(curso_)
        print("creando un nuevo curso                                ******************************* ")
        print(curso_)
        session.commit()
        session.refresh(curso_)

def select_instructor_by_id_usuario(id_u:int):
     engine=connect()
     with Session(engine) as session:
          #query=select(Persona).where(Persona.username==email)
          query=select(Instructor,Usuario).where(and_(Usuario.id==id_u,Instructor.usuario_id==Usuario.id))
          #query=query.select(Instructor).where()
          person_usuarios_ss = session.exec(query).all()
          for P, U in person_usuarios_ss:
          #for U in person_usuarios_ss:
               print("............................................................")
                     
               print(P)
               print("............................................................")
                    
               print(U)
               print("............................................................")
                    
                    #self.users.append(P)
                    #print("............................................................")
                    #PersoUsua=DetalleInstructor(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    #self.lista_docentes.append(PersoUsua)
          #query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Docente")
            
          #  person_usuarios_ss = session.exec(query).all()
          #return session.exec(query).one()
          return P.id