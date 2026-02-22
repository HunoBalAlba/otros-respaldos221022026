import reflex as rx
#from .player import Player
from ..model.p_u_model import PersonaUsuario

from ..model.usuario_model import Usuario
from ..model.person_model import Persona
from ..model.p_u_model import PersonaUsuario
from ..model.registrar_p_a_model import Registro

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc, and_

from datetime import date
from datetime import datetime

#from .data_items import Data_items#all_items
# import pandas as pd
# import numpy as np
from typing import List, Dict

#nba_csv = "nbastats.csv"
from ..model.detalle_iscripcion_model import DetalleInscripcion
from ..model.inscripcion_model import Inscripcion
from ..model.curso_model import Curso
from ..model.detalle_curso_model import DetalleCurso
from ..model.instructor_model import Instructor
from ..model.paquete_model import Paquete
from ..model.laboratorio_model import Laboratorio
from ..model.costo_model import Costo

from ..model.detalle_estudiante_inscrito_model import DetalleEstudianteInscrito
from ..model.estudiante_model import Estudiante
from ..model.pago_model import Pago

class PanelAdministradorState(rx.State):
    """The app state."""

    carga_pendiente:bool=True

    search_value: str = ""

    lista_estudiantes:list[PersonaUsuario]=[]

    #lista_detalle_inscripcion:list[DetalleInscripcion]=[]
    #dic_estudiantes_con_cursos:Dict[int,List]={5:[2,6,5,4,8]}
    dic_cursos_con_estudiante:Dict[str,List]={"2":['2','6','5','4','8']}

    dic_todos_los_cursos_con_estudiantes:Dict[str,List]={"2":['2','6','5','4','8']}

    dic_detalle_curso:Dict[str,DetalleCurso]={'5':DetalleCurso()}

    dic_detalle_estudiante_inscrito:Dict[str,DetalleEstudianteInscrito]={'5':DetalleEstudianteInscrito()}
    
    #dic_detalle_curso:Dict[str,List[str]]={'5':["j"]}
    #dic_detalle_curso_str_1:Dict[int,str]={5:str}
    #dic_detalle_instructor_str_2:Dict[int,str]={5:str}
    
    #dic_detalle_estudiante_inscrito:Dict[int,DetalleEstudianteInscrito]={5:DetalleEstudianteInscrito()}

    #dic_cursos_con_estudiante_obj:Dict[int,List]={5:[DetalleEstudianteInscrito()]}

    


    nombre_completo:str=""

    persona_id:int=-1
    id_admin:int=-1
    
    nombre:str=""
    paterno:str=""
    materno:str=""
    ci:str=""
    tipo_u:str=""

    #@rx.background
    def obtener_curso_detalle(self,id_curso:str)->DetalleCurso:
        print("*************************************************************************************************")
        #print(self.dic_detalle_curso[id_curso])
        print("*************************************************************************************************")
        return self.dic_detalle_curso[id_curso]
    
    def obtener_estudiante_por_id_curso(self,id_curso:str)->DetalleEstudianteInscrito:
        print("*************************************************************************************************")
        #print(self.dic_detalle_curso[id_curso])
        print("*************************************************************************************************")
        return self.dic_detalle_estudiante_inscrito[id_curso]
    
    @rx.var
    def sin_cursos_habilitados(self)->bool:
         return len(self.dic_cursos_con_estudiante)==0
    
    def cambiar_nombre(self,persona_id,id_admin,nombre,paterno,materno,ci,tipo_u):
        print("id persona: ", persona_id)
        print(" id admin: ", id_admin)
        self.persona_id=persona_id
        self.id_admin=id_admin
        self.nombre=nombre
        self.paterno=paterno
        self.materno=materno
        self.ci=ci
        self.tipo_u=tipo_u
        self.nombre_completo=nombre+" "+paterno+" "+materno
        
        print("nombre completo: ", self.nombre_completo)

    # @rx.var(cache=True, initial_value=[])
    # def obtener_listaa_estudiates_por_id_curso(self,id_curso:str) -> list[DetalleEstudianteInscrito]:
    #     # lista_es=[]
    #     # for a in self.dic_cursos_con_estudiante[id_curso]:
    #     #     lista_es.append(a)
    #     # return lista_es
    #     return self.dic_detalle_estudiante_inscrito[id_curso]

    @rx.var
    def getListaEstudiantes(self) -> list[PersonaUsuario]:
        return self.lista_estudiantes
    @rx.var
    def getCargaPendiente(self) -> bool:
        return self.carga_pendiente

    #@rx.var(cache=True, initial_value=[])
    #@rx.var
    # def obtener_lista_estudiantes(self) -> list[PersonaUsuario]:

    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("ccargar de la bas ede              datos obtener_lista_estudiantes ")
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

            
        #return  self.lista_estudiantes

    # def cargar_estudiantes_a_la_lista(self) -> list[PersonaUsuario]:
             
    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("ccargar de la base ede datos  solo estudiantes")
    #         query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
            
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

    #     lista_detalle_inscripcion:list[DetalleInscripcion]=[]
    # dic_estudiantes_por_cursos:Dict[int,List]={5:[2,6,5,4,8]}
    # dic_cursos_por_estudiante:Dict[int,List]={5:[2,6,5,4,8]}

    # def cargar_todos_los_cursos(self):
    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("cargar de la base ede datos  cargar_dic_estudiantes_por_cursos")
    #         query = select(Inscripcion)
    #         #query = select(Inscripcion,Curso).where(and_(Curso.estado=="En Curso"))
            
            
    #         lista_ins = session.exec(query).all()

    #         # self.dic_estudiantes_con_cursos.clear()
    #         # #self.users.clear()
    #         # #if tipo_usuario!="Tutor":
    #         # for ii, cc in lista_ins:
    #         #         self.dic_estudiantes_con_cursos.update({ii.estudiante_id:[]})
    #         # for ii, cc in lista_ins:
    #         #     if ii.curso_id not in self.dic_estudiantes_con_cursos[ii.estudiante_id]:
    #         #         self.dic_estudiantes_con_cursos[ii.estudiante_id].extend([ii.curso_id])

    #         # print("::::::::::::::::                         dic_estudiantes_con_cursos                     ::::::::::::::::::::::::::::::::::::::")
    #         # print(self.dic_estudiantes_con_cursos)

    #         self.dic_todos_los_cursos_con_estudiantes.clear()

    #         for ii in lista_ins:
    #                 self.dic_todos_los_cursos_con_estudiantes.update({str(ii.curso_id):[]})
    #         for ii, cc in lista_ins:
    #             if str(ii.estudiante_id) not in self.dic_todos_los_cursos_con_estudiantes[(str(ii.curso_id))]:
    #                 self.dic_todos_los_cursos_con_estudiantes[str(ii.curso_id)].extend([(str(ii.estudiante_id))])
            
    #         print("::::::::::::::::                         dic_todos_los_cursos_con_estudiantes                     ::::::::::::::::::::::::::::::::::::::")
    #         print(self.dic_todos_los_cursos_con_estudiantes)
        
        

    def cargar_dic_estudiantes_por_cursos_actuales(self) :
        self.carga_pendiente=True
        self.cargar_dic_detalle_estudiante_inscrito()
        self.cargar_dic_detalle_curso()
        #self.cargar_dic_detalle_estudiante_inscrito()
        engine=connect()
        with Session(engine) as session:
        
            print("cargar de la base ede datos  cursos")
            query = select(Curso).where(Curso.estado=="En Curso")
            #query = select(Inscripcion,Curso).where(and_(Curso.estado=="En Curso"))
            
            lista_ins = session.exec(query).all()
            self.dic_cursos_con_estudiante.clear()

            for cc in lista_ins:
                    self.dic_cursos_con_estudiante.update({str(cc.id):[]})

            print("::::::::::::::::                         dic_cursos_con_estudiante       solo cursos               ::::::::::::::::::::::::::::::::::::::")
            print("cantidad de cursos: ",self.dic_cursos_con_estudiante)

            print("\ncargar de la base ede datos  estudiantes incritos a cursos")
            query = select(Inscripcion,Curso).where(and_(Curso.estado=="En Curso",Inscripcion.curso_id==Curso.id))
            #query = select(Inscripcion,Curso).where(and_(Curso.estado=="En Curso"))
            lista_ins = session.exec(query).all()

            for ii, cc in lista_ins:
                if str(ii.estudiante_id) not in self.dic_cursos_con_estudiante[(str(ii.curso_id))]:
                    self.dic_cursos_con_estudiante[str(ii.curso_id)].extend([(str(ii.estudiante_id))])
            
            print("::::::::::::::::                         dic_cursos_con_estudiante             ::::::::::::::::::::::::::::::::::::::")
            print("cantidad de estudiantes: ",len(self.dic_cursos_con_estudiante))
            print(self.dic_cursos_con_estudiante)
        

        

        self.carga_pendiente=False
            
                    #self.lista_estudiantes.append(ins_obj)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")
    # def cargar_estudiantes_a_la_lista(self) -> list[PersonaUsuario]:
             
    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("ccargar de la base ede datos  solo estudiantes")
    #         query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
            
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

    #     lista_detalle_inscripcion:list[DetalleInscripcion]=[]
    # dic_estudiantes_por_cursos:Dict[int,List]={5:[2,6,5,4,8]}
    # dic_cursos_por_estudiante:Dict[int,List]={5:[2,6,5,4,8]}

    # def cargar_dic_detalle_estudiante_inscrito(self):
    #     engine=connect()
    #     with Session(engine) as session:

    #         #print("2222222  e ede datos  solo estudiantes desde la bse de datos")
    #         query = select(Persona,Usuario,Estudiante,Inscripcion,Pago).where(and_(Usuario.tipo_u=="Estudiante"
    #                                                                           ,Estudiante.usuario_id==Usuario.id
    #                                                                           ,Persona.id==Usuario.persona_id
    #                                                                           ,Inscripcion.estudiante_id==Estudiante.id
    #                                                                           ,Pago.id==Inscripcion.pago_id))
            
    #         person_usuarios_ss = session.exec(query).all()
    #         self.dic_detalle_estudiante_inscrito.clear()

    #         for P, U,ee,ii ,pp in person_usuarios_ss:
                    
    #                 PersoUsua=DetalleEstudianteInscrito(ci=P.ci,nombre=P.nombre
    #                                                     ,paterno=P.paterno
    #                                                     ,materno=P.materno
    #                                                     ,sexo=P.sexo
    #                                                     ,fecha_n=P.fecha_n
    #                                                     ,id=P.id
    #                                                     ,tipo_u=U.tipo_u
    #                                                     ,celular=U.celular
    #                                                     ,direccion=U.direccion
    #                                                     ,email=U.email
    #                                                     ,username=U.username
    #                                                     ,password=U.password
    #                                                     ,persona_id=U.persona_id
    #                                             ,id_estudiante=ee.id
    #                                             ,nro_registro=ee.nro_registro
    #                                             ,usuario_id=ee.usuario_id

    #                                             ,inscripcion_id=ii.id
    #                                             ,fecha_inscripcion=ii.fecha
    #                                             ,curso_id=ii.curso_id

    #                                             ,pago_id=pp.id 
    #                                             ,saldo=pp.saldo
    #                                             ,token=pp.token
    #                                             ,pago_total=pp.pago_total

                                                
    #                                             )
    #                 ######print(PersoUsua)
    #                 #self.dic_cursos_con_estudiante_obj.update({ii.curso_id:self.dic_cursos_con_estudiante_obj[ii.curso_id]})
    #                 self.dic_detalle_estudiante_inscrito.updadic_detalle_estudiante_inscritote({ee.id:PersoUsua})
            
    #         print(":::::::+++++++++++           cargar_dic_detalle_estudiante_inscrito        +++++++    ::::::::::::::::::::::::::::::::::::::")
    #         print(len(self.dic_detalle_estudiante_inscrito))
    #         print(self.dic_detalle_estudiante_inscrito)
    #         #self.reset_atributos(),
             



             #
    def cargar_dic_detalle_estudiante_inscrito(self) :
             
        engine=connect()
        with Session(engine) as session:

            query = select(Persona,Usuario,Estudiante,Inscripcion,Pago,Curso).where(and_(Usuario.tipo_u=="Estudiante"
                                                                                         ,Estudiante.usuario_id==Usuario.id
                                                                                         ,Persona.id==Usuario.persona_id
                                                                                         ,Estudiante.id==Inscripcion.estudiante_id
                                                                                         ,Pago.id==Inscripcion.pago_id
                                                                                         ,Curso.id==Inscripcion.curso_id
                                                                                         ,Curso.estado=="En Curso"
                                                                                         
                                                                                         ))
            
            person_usuarios_ss = session.exec(query).all()
            self.dic_detalle_estudiante_inscrito.clear()

            for P, U,ee ,ii ,pp , cc in person_usuarios_ss:

                    self.dic_detalle_estudiante_inscrito.update({str(ee.id):DetalleEstudianteInscrito(id=ee.id
                                                                                                      ,password=U.password
                                                                                                      ,username=U.username
                                                                                                      ,email=U.email
                                                                                                    ,direccion=U.direccion
                                                                                                    ,celular=U.celular

                                                                                                    ,persona_id=P.id

                                                                                                    ,tipo_u=U.tipo_u

                                                                                                      ,ci=P.ci
                                                                                                      ,nombre=P.nombre
                                                                                                      ,paterno=P.paterno
                                                                                                      ,materno=P.materno
                                                                                                      ,sexo=P.sexo
                                                                                                      ,fecha_n=P.fecha_n
                                                                                                        
                                                                                                    ,id_estudiante=ee.id
                                                                                                    ,nro_registro=ee.nro_registro
                                                                                                    ,usuario_id=ee.usuario_id
                                                                                                    
                                                                                                    ,inscripcion_id=ii.id
                                                                                                    ,fecha_inscripcion=ii.fecha

                                                                                                    ,pago_id=pp.id
                                                                                                    ,saldo=pp.saldo
                                                                                                    ,token=pp.token
                                                                                                    ,pago_total=pp.pago_total

                                                                                                    ,curso_id=cc.id
                                                                                                    
                                                                                                    )

                                                                                                    
                    })
                    ######print(PersoUsua)
                    #self.lista_estudiantes.append(PersoUsua)

            print("::::::::::::::::   ---------------   dic_detalle_estudiante_inscrito      ------------     ::::::::::::::::::::::::::::::::::::::")
            print("cantidad de cursos dic_detalle_estudiante_inscrito : ",len(self.dic_detalle_estudiante_inscrito) , " :")
            print(self.dic_detalle_estudiante_inscrito)
            print("\n\n\n")
            

    def cargar_dic_detalle_curso(self) :
             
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
            self.dic_detalle_curso.clear()
            
            for cur,ii,uu,per,paq,lab,cost in person_usuarios_ss:
                self.dic_detalle_curso.update({str(cur.id):DetalleCurso(id=cur.id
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
                    
                })

            print("::::::::::::::::   ---------------   dic_detalle_curso      ------------     ::::::::::::::::::::::::::::::::::::::")
            print("cantidad de cursos: ",len(self.dic_detalle_curso) , " :")
            print(self.dic_detalle_curso)
            
        #self.reset_atributos(),
    #@rx.var
    