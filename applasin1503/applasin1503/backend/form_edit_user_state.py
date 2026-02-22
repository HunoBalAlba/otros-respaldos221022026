from datetime import date
from datetime import datetime

from ..backend.table_state_users import TableStateUsers
#from ..backend.tabs_state_users import TabsState

from ..backend.connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc

import reflex as rx
from ..model.usuario_model import Usuario
#from ..service.user_service import select_all_user_service,select_user_by_email_service,create_user_service,delete_user_service

from ..model.person_model import Persona
#from ..service.person_service import select_all_person_service,select_person_by_ci_service,select_person_by_ci_service_one,create_person_service,delete_person_service,create_person_service_get_only_person,delete_person_service_get_only_person

from ..model.p_u_model import PersonaUsuario
#from ..service.p_u_service import select_all_personas_usuarios_service,delete_user_service_id_p,select_all_personas_usuarios_service_by_ci,update_users_service

#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_persona import DatabaseTableStatePersona,loading_data_table_example2,show_customer
#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_solo_personas import DatabaseTableStateSoloPersona,loading_data_table_example2,show_customer

####from ..backend.database_tableState_administradores import DatabaseTableStateAdministrador,loading_data_table_admin
#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_estudiantes import DatabaseTableStateEstudiante,loading_data_table_student
#from app_lasin_11junio.vista_control.vista_registro_usuarios.database_tableState_instructores import DatabaseTableStateInstructores,loading_data_table_instructor



from ..views.notify import notify_component
#from ..backend.user_state import UserState, is_person
import asyncio



from ..model.instructor_model import Instructor
from ..model.administrador_model import Administrador
from ..model.estudiante_model import Estudiante


from ..model.registrar_p_a_model import Registro




import reflex as rx
import requests as rq
import re
###
from ..model.usuario_model import Usuario
from ..model.person_model import Persona
#from ..service.user_service import select_all_user_service,select_user_by_email_service,create_user_service,delete_user_service,select_user_by_ci_service,select_persona_by_ci_service

#from ..service.person_service import obtener_una_persona_por_ci_service

#from fastapi import FastAPI

#app = FastAPI()

'''
@rx.get("/fast")
async def root():
    return {"message": "Hello World"}


'''

class FormEditUserState(rx.State):
    ci:str=""
    id:int
    ci_save:str=""
    nombre:str=""
    paterno:str=""
    materno:str=""
    celular:str=""
    email:str=""
    tipo_u:str=""

    id_persona_editado:int
    id_administrador:int
    #ci_update:int
    #persona_usuario:PersonaUsuario
    #usuario_:Usuario
    #persona_n:Persona=Persona(nombre="",ci="",fecha_n="",materno="",paterno="",sexo="")
    #usuario_n:Usuario=Usuario(celular="",direccion="",email="",estado="",password="",tipo_u="",username="")

    loader: bool=False
    error:bool=False
    error_update_user:bool=True

    valor_sel_ci_verificado:bool=False
    id_update:int

    values: list[str] = ["Administrador", "Estudiante", "Docente"]
    value: str = "Estudiante"

    #user_encontrado:bool=False
    
    ####### campos necesarios para el llenado de formulario de la person o usuario
    @rx.var
    def getCi(self)->str:
        return self.ci
    
 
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
            await asyncio.sleep(5)
            self.error=''
    
    
    def Verificar_ci_en_base_datos(self):
            #self.user_encontrado=False
            try:
                #print("**********                                      ************")
                self.personas_2=obtener_una_persona_por_ci(self.ci)
                print(self.personas_2)


                
                #print("..................................")
                #for uu in self.personas_2:
                #self.ci=self.personas_2.ci
                #self.nombre=self.personas_2.nombre
                #self.materno=self.personas_2.materno
                #self.paterno=self.personas_2.paterno
                #self.user_encontrado=True
                #self.set_celular(self.personas_2.ce)
                #self.set_email(self.personas_2.ci)
                #self.set_tipo_u(self.personas_2.ci)
                
                #print("____________________________________________                               ______________________")
                #print("        **   ",self.personas_2.ci,"   **")
                #print("____________________________________________")


                #print("su Ci es:  ",self.ci)
                #print("____________________________________________")
                #print("..................................")
                if self.ci_save==self.personas_2.ci:
                    self.valor_sel_ci_verificado=False
                    return False
                self.valor_sel_ci_verificado=True
                return True
            except BaseException as be:
                #self.user_encontrado=False
                self.valor_sel_ci_verificado=False
                return False
           
    #ci_existe_en_la_base_datos
    def cargar_usuario_editar(self,persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str,id_admin:str):
        self.ci=ci
        self.ci_save=ci
        self.nombre=nombre
        self.paterno=paterno
        self.materno=materno
        
        self.id_persona_editado=persona_id
        self.id_administrador=id_admin

        self.celular=celular
        self.email=email
        self.tipo_u=tipo_u
        self.error_update_user=True

    



    def recargar_edit_user(self):
        self.ci=self.ci
        self.nombre=self.nombre
        self.paterno=self.paterno
        self.materno=self.materno

        self.celular=self.celular
        self.email=self.email
        self.tipo_u=self.tipo_u

        """
        if self.user_encontrado:
            self.set_ci(self.ci)
            self.set_nombre(self.nombre)
            self.set_paterno(self.paterno)
            self.set_materno(self.materno)
                    
            self.set_celular(self.celular)
            self.set_email(self.email)
            self.set_tipo_u(self.tipo_u)
        """

    @rx.event(background=True)
    async def editar_user(self,data:dict):

        async with self:
            try:
                fecha_actual = datetime.now()
                #personas_1=(ci=data['ci'],nombre=data['nombre'],paterno=data['paterno'],materno=data['materno'],sexo='Sin definir',fecha_n=str(fecha_actual))
                #self.Usuarios=create_user_service(password=data['ci'],username=data['ci'],email=data['email'],tipo_u=data['tipo_u'],estado='activo',celular=data['celular'],persona_id=id_p)  
                
                person=Persona(id=self.id_persona_editado,ci=data['ci'],nombre=data['nombre'],paterno=data['paterno'],materno=data['materno'],sexo='Sin definir',fecha_n=str(fecha_actual))
                user=Usuario(password=data['ci'],username=data['ci'],email=data['email'],tipo_u=data['tipo_u'],estado=True,celular=data['celular'],persona_id=self.id_persona_editado)
                
                id_loggg=self.id_administrador
                cii=data['ci']
                update_users(persona=person,usuario=user,id_log=id_loggg,ci_=cii)
                self.error_update_user=False

                print("-------------------               se ha editado con exito ----------------------")
                #TableStateUsers.load_entries(TableStateUsers.tipo_user)
                print("-----------------------------------------")
                #TableStateUsers.load_entries(TableStateUsers.tipo_user)
                #self.reset_de_atributos()
                #TableStateUsers.load_entries(TableStateUsers.tipo_user)
                #print(TableStateUsers.tipo_user)
                return rx.redirect("index_a")
            except BaseException as be:
                self.error_update_user=True
                print(" hubo error al editar usuario      ",be.args)
                self.error=be.args
                
            #finally:
                #UserState.get_all_user
        await self.handlenotify()

    @rx.var
    def email_format_invalid(self)->bool:
        if self.mail_empty:
            return False
        return not (re.match(r"[^@]+@[^@]+.[^@]+",self.email)and "example@mail.com")
    

    @rx.var
    def invalid_cedula_identidad(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #return  not (self.ci.isdigit() and not (self.Verificar_ci_en_base_datos()))
        return  not (self.ci_existe_en_la_base_datos)
    
    @rx.var
    def ci_es_numero(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #not (self.nombre.isalpha() and not self.nombre_empty)
        #return  (self.ci.isdigit() and not self.ci_empty)
        return  (self.ci.isdigit())
    
    @rx.var
    def ci_existe_en_la_base_datos(self)->bool:  ###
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
        return  not (self.nombre.strip())
    @rx.var
    def invalid_paterno(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        return  not (self.paterno.strip())
    @rx.var
    def invalid_materno(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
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
        return not (self.nombre.isalpha() and not self.nombre_empty)
    @rx.var
    def paterno_tienen_numeros(self)->bool:
        return not (self.paterno.isalpha() and not self.paterno_empty)
    @rx.var
    def materno_tienen_numeros(self)->bool:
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
        return(
              ( self.ci_existe_en_la_base_datos or self.ci_empty)
            or self.nombre_tienen_numeros
            or (self.paterno_tienen_numeros or self.materno_tienen_numeros)
            
            #or self.mail_empty
            or (self.invalid_celular)
            
        )


########################
    #@rx.var
    def reset_de_atributos(self):
        self.set_ci("")

        self.set_nombre("")
        self.set_paterno("")
        self.set_materno("")
        self.set_celular("")
        self.set_email("")
        self.set_tipo_u("")

        self.id_update=""


##############
    def change_value_select_tipo_u(self, val:str):
        #self.tab_selected = f"{val} clicked!"
        self.value = val
        #self.tab_value=val


########################################  conexion a base de datos 
def select_personas_usuario_by_ci(id_:int):
     engine=connect()
     with Session(engine) as session:
          statement=select(Persona,Usuario).join(Persona).where(Persona.id==id_)
          return session.exec(statement).all()
   
#################################
def update_users(persona:Persona,usuario:Usuario,id_log:int,ci_:str):
    engine=connect()
    with Session(engine) as session:
            statement = select(Persona).where(Persona.id==persona.id)  
            results = session.exec(statement)  
            person = results.one()  
            print("persona 1:", person)  

            statement = select(Usuario).where(usuario.persona_id==Usuario.persona_id)  
            results = session.exec(statement)  
            user = results.one()  
            print("usuario 2:", user)  

            person.ci=persona.ci
            person.nombre=persona.nombre
            person.paterno=persona.paterno
            person.materno=persona.materno

            session.add(person)  

            user.celular=usuario.celular
            user.email=usuario.email
            if usuario.tipo_u!=user.tipo_u:
              #["Administrador", "Estudiante", "Docente","Tutor"]
                statement = select(Registro).where(Registro.usuario_id==user.id)  
                results = session.exec(statement)  
                registro_1 = results.one()  
                #print("persona 1:", person) 
                registro_1.estado=False
                session.add(registro_1) 

                

                if usuario.tipo_u=="Administrador":
                    print("CAAMBIAR un nuevo administrador")
                    #cambiar_de_estado_administrador_deshabilitar(id_usuario:int)
                    admin=Administrador(usuario_id=usuario.id)
                    crear_administrador(admin=admin)

                   
                elif user.tipo_u=="Estudiante":
                    print("CAAMBIAR un nuevo estudiante")
                    est=Estudiante(usuario_id=usuario.id,nro_registro=f"E-{usuario.id}-{ci_}")
                    crear_estudiante(est=est)
                    
                elif user.tipo_u=="Docente":
                    print("CAAMBIAR un nuevo Docente")
                    instr=Instructor(usuario_id=usuario.id,enlace_cv="",nro_contrato="")
                    crear_instructor(instr)
                else:
                    print("se crea un nuevo tutor")

                fecha_actual = datetime.now() 
                reg=Registro(administrador_id=id_log,usuario_id=usuario.id,fecha_r=str(fecha_actual))
                    #create_un_registro(reg)
                session.add(reg)

            
            
                  
            user.tipo_u=usuario.tipo_u 
            
            session.add(user)  

            session.commit()  
            session.refresh(person)  
            session.refresh(user)


            print("Updated persona 1:", person)  
            print("Updated usuer 2:", user)  

            if usuario.tipo_u!=user.tipo_u:
                
                session.refresh(registro_1) 
                session.refresh(reg) 
                print("Updated registro :", reg) 


def obtener_una_persona_por_ci(ci:str):
    engine=connect()
    with Session(engine) as session:
          #query=select(Persona).where(Persona.username==email)
        query=select(Persona).where(Persona.ci==ci)
          # select * from 
        return session.exec(query).one()
    
####################################

#def eliminar_administrador_por_id_usuario(id_a:int):

#def cambiar_estado_del_registro(id_usuario:int):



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
