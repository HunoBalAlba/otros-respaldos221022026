from datetime import date
from datetime import datetime

from typing import Union, List

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc

from .table_state_users import TableStateUsers

import reflex as rx
from ..model.usuario_model import Usuario
#from ..service.user_service import select_all_user_service,select_user_by_email_service,create_user_service,delete_user_service

from ..model.person_model import Persona
#from ..service.person_service import select_all_person_service,select_person_by_ci_service,select_person_by_ci_service_one,create_person_service,delete_person_service,create_person_service_get_only_person,delete_person_service_get_only_person

from ..model.instructor_model import Instructor
from ..model.administrador_model import Administrador
from ..model.estudiante_model import Estudiante


from ..model.registrar_p_a_model import Registro
#from ..service.instructor_service import select_all_person_service

from ..model.p_u_model import PersonaUsuario
#from ..service.p_u_service import select_all_personas_usuarios_service,delete_user_service_id_p


import asyncio

import reflex as rx
import requests as rq
import re
###
from ..model.usuario_model import Usuario
from ..model.person_model import Persona
#from ..service.user_service import select_all_user_service,select_user_by_email_service,create_user_service,delete_user_service,select_user_by_ci_service,select_persona_by_ci_service

#from ..service.person_service import obtener_una_persona_por_ci_service
from .form_edit_user_state import FormEditUserState
#from fastapi import FastAPI

#app = FastAPI()

'''
@rx.get("/fast")
async def root():
    return {"message": "Hello World"}


'''
from ..model.horario_model import Horario

class FormCreateHorarioState(rx.State):
    hora_inicio:str=""
    hora_final:str=""
    dias:str    
    
    values_dias: list[str] = ["Lunes a Viernes", "Sólo Sábados", "Lunes y Miercoles","Martes y Jueves"]
    value_dia: str = "Lunes a Viernes"
    
    lista_horarios:List[Horario] = []

    loader: bool=False
    error=False
    error_save_user=True
    
    id_update=int

    
    def Verificar_laboratorio_en_base_datos(self):
            #FormCreateUserState.set_nombre
            try:
                #print("**********")
                if self.ci!="":

                    personas_2=obtener_una_persona_por_ci(self.ci)
                    cad=personas_2.nombre+" "+personas_2.paterno+" "+personas_2.materno
                    print("eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
                    print(cad)

                    self.setvar("ci_nombre_existe", cad)
                    
                    return True
                else:
                    self.setvar("ci_nombre_existe", "")
                    return False

            except BaseException as be:
                self.setvar("ci_nombre_existe", "")
                return False

    def reset_de_atributos(self):
        self.setvar("ci", "")
        self.setvar("nombre", "")
        self.setvar("paterno", "")
        self.setvar("materno", "")

        self.setvar("celular", "")
        self.setvar("email", "")
        self.setvar("tipo_u", "")
        
        self.setvar("error_save_user",True)

        self.setvar("value","Estudiante")
        self.list_p_u_creado.clear()



    def reset_de_ci_save(self):
        if  not self.loader:
            self.setvar("ci_save", "")
            self.setvar("ci", "")
            
       

    @rx.event(background=True)
    async def crear_nuevo_horario(self,data:dict):

        async with self:
            try:
                
                #self.reset_de_atributos()
                #self.reset_de_atributos()
                fecha_actual = datetime.now()
                print("de creacion de horarioooooooooooo  fecha accct:::::     ",fecha_actual)
                print(" fecha cad      :.   ",str(fecha_actual))
                
                horario_1=Horario(hora_inicio=data['hora_inicio'],hora_final=data['hora_final'],dias=data['dias'])
                self.lista_horarios=create_horario(horario_1)
                print("lista de horarios:                         :::::::::::")
                print(self.lista_horarios)

                return rx.redirect("/index_a")
                
                
            except BaseException as be:
                    self.error_save_user=True
                    print(" zzzzzzzzz    ",be.args)
                    self.error=be.args
            #finally:
                #TableStateUsers.load_entries(TableStateUsers.tipo_user)
        await self.handlenotify()

    
    async def handlenotify(self):
        async with self:
            await asyncio.sleep(10)
            self.error=''
    
    #@rx.var
    def invalid_nombre(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.nombre.strip())
    #@rx.var
    def invalid_ubicacion_gps(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.ubicacion_gps.strip())
    #@rx.var
    def invalid_cupo(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.cupo.strip())
    #@rx.var
    def invalid_direccion(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.direccion.strip())
    
    #@rx.var
    def nombre_empty(self)->bool:
        return not self.nombre.strip()
    #@rx.var
    def ubicacion_gps_empty(self)->bool:
        return not (self.ubicacion_gps.strip())
    #@rx.var
    def cupo_empty(self)->bool:
        return not (self.cupo.strip())
    #@rx.var
    def direccion_empty(self)->bool:
        return not (self.direccion.strip())
    

    #@rx.var
    def nombre_tienen_numeros(self)->bool:
        cad=self.nombre.strip()
        lista_nombre=cad.split()
        bandera=False
        for a in lista_nombre:
            if not a.isalpha():
                bandera=True

        #return not (self.nombre.isalpha() and not self.nombre_empty)
        return not (not self.nombre_empty and not bandera)
    #@rx.var
    def paterno_tienen_numeros(self)->bool:
        return not (self.paterno.isalpha() and not self.paterno_empty)
    #@rx.var
    def materno_tienen_numeros(self)->bool:
        a=self.materno.isalpha()
        if self.materno_empty:
            #print("   verificando si es ta vacio  el campo materno  :::::::    ", self.materno_empty)
            return False
        elif a:
            return False
        else:
            return True
        


    #@rx.var
    def validate_fields(self)->bool:
       
        return(
              ( self.ci_existe_en_la_base_datos or self.ci_empty)
            or self.nombre_tienen_numeros
            or (self.paterno_tienen_numeros or self.materno_tienen_numeros)
            
            #or self.mail_empty
            or (self.invalid_celular)
            
        )
    
    def recargar_edit_user_5454545(self,persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str):
        
            
        FormEditUserState.ci=ci
        FormEditUserState.ci_save=ci
        FormEditUserState.nombre=nombre
        FormEditUserState.paterno=paterno
        FormEditUserState.materno=materno

        FormEditUserState.celular=celular
        FormEditUserState.email=email
        FormEditUserState.tipo_u=tipo_u

        
        FormEditUserState.id_update=persona_id
        FormEditUserState.error_update_user=True

        print("FormEditUserState.ci",FormEditUserState.ci)
        print("FormEditUserState.nombre",FormEditUserState.nombre)

        return rx.redirect("/index_a")

"""
    @rx.var
    def validate_fields_676(self)->bool:
        return(
            not  (self.invalid_cedula_identidad)
            and self.nombre_tienen_numeros
            and (self.paterno_tienen_numeros or self.materno_tienen_numeros)
            
            #or self.mail_empty
            and (self.invalid_celular)
            
        )



"""


#####################################################    conectando a la base de datos     ##############################


def create_person_get_only_person(persona:Persona):
    engine=connect()
    with Session(engine) as session:
        session.add(persona)
        session.commit()
        ####################################################  selecionando solo personas que no sean usuarios
        statement=select(Persona).where(Usuario.persona_id==Persona.id )
        results = session.exec(statement)
        per_usu=results.all()

        lista_id=[]

        for pp in per_usu:
            lista_id.append(pp.id)
        #print("lista de id :", lista_id)

        statement=select(Persona).where((col(Persona.id).not_in(lista_id)))
        #results = session.exec(statement).all()
        return session.exec(statement).all()

def create_person(persona:Persona):
    engine=connect()
    with Session(engine) as session:
        session.add(persona)
        session.commit()
        ####################################################  selecionando solo personas que no sean usuarios
        

        statement=select(Persona)
        #results = session.exec(statement).all()
        return session.exec(statement).all()
    
    
def select_persona_by_ci(ci:str):
     engine=connect()
     with Session(engine) as session:
          #query=select(Persona).where(Persona.username==email)
          query=select(Persona).where(Persona.ci==ci)#.join(Usuario).join(Registro).where(Registro.estado==True)
          #query = select(Persona,Usuario).join(Usuario).join(Registro).where(Registro.estado==True).where(Usuario.persona_id==Persona.id) 
            
          # select * from 
          return session.exec(query).all()

def create_user_9999999999999999(user:Usuario):
    engine=connect()
    with Session(engine) as session:
        session.add(user)
        session.commit()
        query=select(Usuario)
        # select * from 
        return session.exec(query).all()


    
###################### Administrador
def crear_administrador(admin:Administrador):
    engine=connect()
    with Session(engine) as session:
        session.add(admin)
        session.commit()
        session.refresh(admin)


###################### estudinate
def crear_estudiante(est:Estudiante):
    engine=connect()
    with Session(engine) as session:
        session.add(est)
        session.commit()
        session.refresh(est)



###################### instructor
def crear_instructor(ins:Instructor):
    engine=connect()
    with Session(engine) as session:
        session.add(ins)
        session.commit()
        session.refresh(ins)


##################      persona

def obtener_una_persona_por_ci(ci:str):
    engine=connect()
    with Session(engine) as session:
          #query=select(Persona).where(Persona.username==email)
        #query=select(Persona).join(Usuario).join(Registro).where(Usuario.id==Registro.usuario_id).where(Registro.estado==True).where(Persona.ci==ci)
        query=select(Persona).where(Persona.ci==ci)
        
          # select * from 
        return session.exec(query).one()
    
##########################  usuario
def create_horario(horario:Horario):
    engine=connect()
    with Session(engine) as session:
        session.add(horario)
        session.commit()
        query=select(Horario)
        # select * from 
        return session.exec(query).all()
    
def select_usuario_by_ci(id_p:int):
     engine=connect()
     with Session(engine) as session:
          #query=select(Persona).where(Persona.username==email)
          query=select(Usuario).where(Usuario.persona_id==id_p)
          # select * from 
          return session.exec(query).all()
     
##################################  guardar registro en la base de datos

def create_un_registro(registro:Registro):
    engine=connect()
    with Session(engine) as session:
        session.add(registro)
        print("rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr   ddd: ")
        print(registro)
        session.commit()
        session.refresh(registro)