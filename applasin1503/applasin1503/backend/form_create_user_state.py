from datetime import date
from datetime import datetime

from typing import Union, List

from ..backend.connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc

from ..backend.table_state_users import TableStateUsers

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



#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_persona import DatabaseTableStatePersona,loading_data_table_example2,show_customer
#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_solo_personas import DatabaseTableStateSoloPersona,loading_data_table_example2,show_customer

####from ..backend.database_tableState_administradores import DatabaseTableStateAdministrador,loading_data_table_admin
#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_estudiantes import DatabaseTableStateEstudiante,loading_data_table_student
#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_instructores import DatabaseTableStateInstructores,loading_data_table_instructor



#from ..views.notify import notify_component
#from ..backend.user_state import UserState, is_person
import asyncio








import reflex as rx
import requests as rq
import re
###
from ..model.usuario_model import Usuario
from ..model.person_model import Persona
#from ..service.user_service import select_all_user_service,select_user_by_email_service,create_user_service,delete_user_service,select_user_by_ci_service,select_persona_by_ci_service

#from ..service.person_service import obtener_una_persona_por_ci_service
from ..backend.form_edit_user_state import FormEditUserState
#from fastapi import FastAPI

#app = FastAPI()

'''
@rx.get("/fast")
async def root():
    return {"message": "Hello World"}


'''

class FormCreateUserState(rx.State):
    ci:str=""
    ci_save:str=""
    nombre:str=""
    paterno:str=""
    materno:str=""
    celular:str=""
    email:str=""
    #tipo_u:str=""
    
    #persona_n:Persona=Persona(nombre="",ci="",fecha_n="",materno="",paterno="",sexo="")
    #usuario_n:Usuario=Usuario(celular="",direccion="",email="",estado="",password="",tipo_u="",username="")

    list_p_u_creado:List[PersonaUsuario] = []
    loader: bool=False
    error=False
    error_save_user=True
    
    id_update=int

    values: list[str] = ["Administrador", "Estudiante", "Docente"]
    #value: str = "Estudiante"
    tipo_u:str="Estudiante"

    ci_anterior:str=""
    ci_nombre_existe:str=""
    es_duplicado_ci:bool=True
    ##p_editar:Persona
    #u_editar:Usuario
    ####### campos necesarios para el llenado de formulario de la person o usuario

    @rx.var
    def detalles_habilitado(self)->bool:
        return not(self.getEs_duplicado_ci or self.ci!="")
    

    @rx.event
    def change_value_nombre(self, value: str):
        """Change the select value var."""
        self.nombre = value.upper()

    @rx.var
    def getCi(self)->str:
        return self.ci
    
    @rx.var
    def getCi_nombre_existe(self)->str:
        return self.ci_nombre_existe
    
    @rx.var
    def getEs_duplicado_ci(self)->bool:
        if self.ci_es_numero :
            return self.es_duplicado_ci
        else:
            return False
    
    @rx.var
    def getNombre(self)->str:
        return self.nombre
    @rx.var
    def getPaterno(self)->str:
        return self.paterno
    @rx.var
    def getMaterno(self)->str:
        return self.materno
    @rx.var
    def getTipoUsuario(self)->str:
        return self.tipo_u
    @rx.var
    def getEmail(self)->str:
        return self.email
    @rx.var
    def getCelular(self)->str:
        return self.celular
    

    @rx.var
    def getError(self)->bool:
        return self.error
    @rx.var
    def getLoader(self)->bool:
        return self.loader
    
    async def handlenotify(self):
        async with self:
            await asyncio.sleep(10)
            self.error=''
    
    
    def Verificar_ci_en_base_datos(self):
            #FormCreateUserState.set_nombre
            try:
                print("**********  buscar ci:",self.ci)
                if self.ci!="":
                    
                    personas_3=obtener_una_persona_por_ci(self.ci)
                    cad=personas_3.nombre+" "+personas_3.paterno+" "+personas_3.materno
                    print("eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
                    print(cad)
                    self.es_duplicado_ci=True
                    self.setvar("ci_nombre_existe", cad)
                    
                    return True
                else:
                    self.es_duplicado_ci=False
                    self.setvar("ci_nombre_existe", "")
                    return False

            except BaseException as be:
                self.es_duplicado_ci=False
                print("verificacion de ci : no encontrado")
                self.setvar("ci_nombre_existe", "")
                return False

    def reset_de_atributos(self):
        self.setvar("ci", "")
        self.setvar("nombre", "")
        self.setvar("paterno", "")
        self.setvar("materno", "")

        self.setvar("celular", "")
        self.setvar("email", "")

        self.setvar("es_duplicado_ci", True)
        #self.setvar("tipo_u", "")
        
        self.setvar("error_save_user",True)

        self.setvar("tipo_u","Estudiante")
        self.list_p_u_creado.clear()



    def reset_de_ci_save(self):
        if  not self.loader:
            self.setvar("ci_save", "")
            self.setvar("ci", "")
            
       

    @rx.event(background=True)
    async def create_new_user(self,id_logo:str):

        async with self:
            try:
                print("........................   id_logo  id_logo  id_logo :      ",id_logo , "............................")
                
                id_log=int(id_logo)
                #self.reset_de_atributos()
                #self.reset_de_atributos()
                fecha_actual = datetime.now()
                print("fecha accct:::::     ",fecha_actual)
                print(" fecha cad      :.   ",str(fecha_actual))
                personas_1=Persona(ci=self.ci,nombre=self.nombre,paterno=self.paterno,materno=self.materno,sexo='Sin definir',fecha_n=str(fecha_actual))
                create_person(personas_1)
                
                personas_2=select_persona_by_ci(self.ci)
               
                print("               tipo de usuario ",self.tipo_u)
                print("                            ci ",personas_2[0].id)
                print("tipo_u::::::::::::::::::::::::  ",self.tipo_u)
             
                self.ci_save=self.ci
                self.error_save_user=False
                
                cad_id=personas_2[0].id
                
                print("creando un ",self.tipo_u,"                                         <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<")
                print("el id es : ",cad_id)
                id_p=int(cad_id)
                
                user_save=Usuario(password=self.ci,username=self.ci,email=self.email,tipo_u=self.tipo_u,celular=self.celular,persona_id=id_p)  
                
                Usuarios=create_user(user_save)
                self.list_p_u_creado.clear()
                p_u=PersonaUsuario(
                    password=self.ci,
                    username=self.ci,
                    email=self.email,
                    estado=True,

                    celular=self.celular,
                    persona_id=id_p,
                    tipo_u=self.tipo_u,

                    ci=self.ci,
                    nombre=self.nombre,
                    paterno=self.paterno,
                    materno=self.materno,
                    sexo='Sin definir',
                    fecha_n=str(fecha_actual),
                )
                               
                self.list_p_u_creado.append(p_u)
                print("-----------------------------         lista del ultimo usuario creado")
                print(self.list_p_u_creado)
                print("-----------------------------        ++++++++++++++++++++++")
                #tipo_usuario=data['tipo_u']

                user_2=select_usuario_by_ci(id_p)
                id_u=user_2[0].id
                if self.tipo_u=="Administrador":
                    print("crear un nuevo administrador")
                    admin=Administrador(usuario_id=id_u)
                    crear_administrador(admin=admin)
                   
                elif self.tipo_u=="Estudiante":
                    print("crear un nuevo estudiante")
                    est=Estudiante(usuario_id=id_u,nro_registro=f"E-{id_u}-{self.ci}")
                    crear_estudiante(est=est)
                    
                elif self.tipo_u=="Docente":
                    print("crear un nuevo Docente")
                    instr=Instructor(usuario_id=id_u,enlace_cv="",nro_contrato="")
                    crear_instructor(instr)
                else:
                    print("se crea un nuevo tutor")
                
                #id_ll=int(F"{LoginState.id_login}")
                #print(" ......................................  ",id_ll)
                #print(" ......................................  ",type(id_ll))
                #print(f"{LoginState.getUssername}")
                #print("........................         ",LoginState.getId_login)
                
                #reg=Registro(administrador_id=int(data['id_login']),usuario_id=id_u,fecha_r=str(fecha_actual),estado=True)
                #if int(data['id_login']==-1):
                #""    reg=Registro(administrador_id=1,usuario_id=id_u,fecha_r=str(fecha_actual))
                
                #else:
                print("........................   id_log  id_log id_log :      ",id_log , "............................")
                reg=Registro(administrador_id=id_log,usuario_id=id_u,fecha_r=str(datetime.now()))
                
                create_un_registro(reg)
                self.ci_anterior=self.ci+" - "+self.nombre+" - "+self.paterno
                self.reset_de_atributos()


                #return rx.redirect("/")
                return rx.toast.success(f"Se ha creado con éxito al usuario {self.ci_anterior} ")
                
                
            except BaseException as be:
                    self.error_save_user=True
                    print(" zzzzzzzzz    ",be.args)
                    self.error=be.args
                    return rx.toast.error("Hubo un Error al crear un usuario!")
            #finally:
                #TableStateUsers.load_entries(TableStateUsers.tipo_user)
        await self.handlenotify()

    @rx.var
    def email_format_invalid(self)->bool:
        if self.mail_empty:
            return False
        return not (re.match(r"[^@]+@[^@]+.[^@]+",self.email)and "example@mail.com")
    
    def actualizar_select_tipo_user(self,tipo_u):
        self.tipo_u=tipo_u

    @rx.var
    def invalid_cedula_identidad_88(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #return  not (self.ci.isdigit() and not (self.Verificar_ci_en_base_datos()))
        #return  not (self.ci_existe_en_la_base_datos)
        return False
    
    @rx.var
    def ci_es_numero(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #not (self.nombre.isalpha() and not self.nombre_empty)
        #return  (self.ci.isdigit() and not self.ci_empty)
        return  (self.ci.isdigit())
    

    #@rx.var
    def cambiar_imput_ci(self,text):  ###
        print("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
        self.ci=text
        if self.ci_es_numero:
            varr=self.Verificar_ci_en_base_datos()
            print("valor booleano : ",varr)

    #@rx.var
    def ci_existe_en_la_base_datos_333(self):  ###
        print("                auxxxxxxxxxxxxxxxxxxxx    ")
        #return not (self.cedula_identidad.isalnum())
        if self.ci_es_numero:
            return  self.Verificar_ci_en_base_datos()
        return False
    """
    @rx.var
    def verificando_cedula_identidad_55_33333333333(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        if not(self.invalid_cedula_identidad):
            print("es numero           lllllllllllll   333333333333")
            print("*************************************")
            self.Verificar_ci_en_base_datos()
        return self.invalid_cedula_identidad
    """


    @rx.var
    def invalid_nombre(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #self.nombre=self.nombre.upper()
        #self.setvar("nombre", self.nombre.upper())
        return  not (self.nombre.strip())
    @rx.var
    def invalid_paterno(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #self.setvar("paterno", self.paterno.upper())
        return  not (self.paterno.strip())
    @rx.var
    def invalid_materno(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #self.setvar("materno", self.materno.upper())
        return  not (self.materno.strip())
    @rx.var
    def invalid_email(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.email.strip())
    @rx.var
    def invalid_celular(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.celular.isdigit()) 
    

    @rx.var
    def nombre_empty(self)->bool:
        return not self.nombre.strip()
    @rx.var
    def paterno_empty(self)->bool:
        return not (self.paterno.strip())
    @rx.var
    def materno_empty(self)->bool:
        return not (self.materno.strip())
    @rx.var
    def ci_empty(self)->bool:
        return not (self.ci.strip())
    @rx.var
    def mail_empty(self)->bool:
        return not (self.email.strip())
    @rx.var
    def celular_empty(self)->bool:
        return not (self.celular.strip())
    
    @rx.var
    def nombre_tienen_numeros(self)->bool:
        
        cad=self.nombre.strip()
        lista_nombre=cad.split()
        bandera=False
        for a in lista_nombre:
            if not a.isalpha():
                bandera=True
        #self.setvar("nombre", self.nombre.upper())
        #return not (self.nombre.isalpha() and not self.nombre_empty)
        return not (not self.nombre_empty and not bandera)
    @rx.var
    def paterno_tienen_numeros(self)->bool:
        #self.setvar("paterno", self.paterno.upper())
        return not (self.paterno.isalpha() and not self.paterno_empty)
    @rx.var
    def materno_tienen_numeros(self)->bool:
        #self.setvar("materno", self.materno.upper())
        a=self.materno.isalpha()
        
        if self.materno_empty:
            #print("   verificando si es ta vacio  el campo materno  :::::::    ", self.materno_empty)
            return False
        elif a:
            return False
        else:
            return True
        


    @rx.var
    def validate_fields(self)->bool:
        self.nombre=self.nombre.upper()
        self.paterno=self.paterno.upper()
        self.materno=self.materno.upper()
        
        #self.setvar("nombre", self.nombre.upper())
        #self.setvar("materno", self.materno.upper())
        #self.setvar("paterno", self.paterno.upper())
        #print("oooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo")
        #print(f"ci_existe_en_la_base_datos: {self.ci_existe_en_la_base_datos}")
        #print(f"self.nombre_tienen_numeros: {self.nombre_tienen_numeros}")
        #print(f"ci_existe_en_la_base_datos: {self.ci_existe_en_la_base_datos}")

        #print(f"self.es_duplicado_ci: {self.getEs_duplicado_ci}")
        #print(f"self.materno_tienen_numeros {self.materno_tienen_numeros}")
        #print(f"self.celular_empty: {self.celular_empty}")
        #print(f"self.invalid_celular: {self.invalid_celular}")
        #print("oooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo")

        return(
              ( self.getEs_duplicado_ci or self.ci_empty or not self.ci_es_numero )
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
def is_person_444():
    return FormCreateUserState.tipo_u=='Tutor'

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
def create_user(user:Usuario):
    engine=connect()
    with Session(engine) as session:
        session.add(user)
        session.commit()
        query=select(Usuario)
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