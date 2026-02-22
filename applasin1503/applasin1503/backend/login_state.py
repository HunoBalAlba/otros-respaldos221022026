
import reflex as rx
# import requests as rq
import re
###
# from ..model.usuario_model import Usuario
# from ..model.person_model import Persona
#from ..service.user_service import select_all_user_service,select_user_by_email_service,create_user_service,delete_user_service,select_user_by_ci_service,select_persona_by_ci_service

from ..model.usuario_model import Usuario
from ..model.person_model import Persona

from ..model.estudiante_model import Estudiante
from ..model.instructor_model import Instructor
from ..model.administrador_model import Administrador

from .connect_db import connect
from sqlmodel import Session, select,and_


#from fastapi import FastAPI

#app = FastAPI()

'''
@rx.get("/fast")
async def root():
    return {"message": "Hello World"}


'''

class LoginState(rx.State):
    id_login:int=0
    loader: bool=False
    username:str=""
    #username:str="example@mail.com"
    cedula_identidad:str
    password:str
    name:str="Explorador de Vida"
    avatar_name:str=""
    tipo_usuario:str='p'
    tipo_usuario_cadena:str='Autodidacta'

    id_estudiante_login:int=0
    id_docente_login:int=0
    id_administrador_login:int=0
    
    email:str
    error=False
    #usuario:User
    estado:bool=False #si se ha inicado como usuario de la app web
    ruta_perfil:str="Iniciar Secion"
    #dict_tipo_usuario:dict={'e':'Estudiante','a':'Administrador','d':'Docente','p':'Público'}
    dict_tipo_usuario={'e':'Estudiante','a':'Administrador','d':'Docente','p':'Público'}
    #dict_tipo_usuario= {'e': 1, 'a': 2, 'd': 3, 'p': 4}
    #tipo_usuario_cadena:str
    
    
    def primera_letra_palabra(self,cadena:str):
        palabras = cadena.split(" ")
        nueva_cadena = ""
        for p in palabras:
            print("palabra :::::      ",p)
            if len(p)>0:
                print(" >>>>>>>>>>>   ",p[0])
                nueva_cadena = nueva_cadena + p[0]
        self.avatar_name= nueva_cadena.upper()
        print("--------------------------               avatar             -----------")
        print(self.avatar_name)

    @rx.var
    def is_estudent(self)-> bool:
        return self.tipo_usuario=='e'
    @rx.var
    def is_Docente(self)-> bool:
        return self.tipo_usuario=='d'
    @rx.var
    def is_Administrador(self)-> bool:
        return self.tipo_usuario=='a'
    @rx.var
    def is_public(self)-> bool:
        return self.tipo_usuario=='p'
    
    @rx.var
    def get_id_administrador_login(self)-> int:
        return self.id_administrador_login

        #id_administrador_login
    @rx.var
    def obtener_tipo_usuario(self)-> str:
        return self.dict_tipo_usuario.get(self.getTipoUsuario)
    
    @rx.var
    def getAvatar_name(self)-> str:
        return self.avatar_name
    @rx.var
    def getRutaPerfil(self)-> str:
        return self.ruta_perfil
    # @rx.var
    # def getEmail(self)-> str:
    #     return self.email
    @rx.var
    def getUssername(self)-> str:
        return self.username
    @rx.var
    def getPassword(self)-> str:
        return self.password
    @rx.var
    def getError(self)-> bool:
        return self.error
    @rx.var
    def getEstado(self)-> bool:
        return self.estado
    @rx.var
    def getName(self)-> str:
        return self.name
    @rx.var
    def getTipoUsuario(self)-> str:
        return self.tipo_usuario

    @rx.event(background=True)
    async def loginService(self,data:dict):
        async with self:
            self.loader=True
            self.error=False
            self.ruta_perfil="Iniciar Secion"
            #response=rq.post('http://localhost:8080/auth/login',json=data,headers={"Content-Type":"applicacion/json"})
            #response=rq.post('http://localhost:8000/',json=data,headers={"Content-Type":"aplicacion/json"})
            #if response.status_code==200:
            #users=select_user_by_email_service(self.username)
            users=select_user_by_ci(self.username)
            
            
            if len(users)!=0:
                

                for user in users:
                    print(user)
                    usuario:Usuario=user
                    self.email=usuario.email
                    #print(self.getName)
                    #print(self.getEmail)
                    #self.estado=True
                    if user.password==self.password:
                        #self.name=usuario.username
                        self.id_login=usuario.id
                        self.tipo_usuario_cadena=usuario.tipo_u

                        print("\n\n\n\n\n\n\n")
                        print("**********************************        usuario          **********************************")
                        print(usuario)
                        print("\n\n\n\n\n\n\n")

                        if usuario.tipo_u=="Estudiante":
                            lista_u=select_estudiante_por_user_id(usuario.id)
                            if len(lista_u)!=0:
                                for uu,ee in lista_u:
                                    self.id_estudiante_login=(ee.id)
                        else:
                            self.id_estudiante_login=0
                        if usuario.tipo_u=="Administrador":
                            lista_u=select_administrador_por_user_id(usuario.id)
                            if len(lista_u)!=0:
                                for uu,ee in lista_u:
                                    self.id_administrador_login=(ee.id)
                                    print("",self.id_administrador_login)
                                    print("eeeeeeeeeeeeeeeeeee     admin id:   ",ee)
                        else:
                            self.id_administrador_login=0
                        if usuario.tipo_u=="Docente":
                            lista_u=select_instructor_por_user_id(usuario.id)
                            if len(lista_u)!=0:
                                for uu,ee in lista_u:
                                    self.id_docente_login=(ee.id)
                        else:
                            self.id_docente_login=0
                            

                        personas_s=select_persona_by_ci(self.username)
                        for per in personas_s:
                            print(user)
                            persona_1:Persona=per
                            #self.id_login=persona_1.id
                            self.name=persona_1.nombre+" "+persona_1.paterno+" "+persona_1.materno
                            self.primera_letra_palabra(self.name)

                        self.estado=True
                        self.ruta_perfil="Mi perfil"
                        #print(self.loader,"   loader")
                        self.loader=False
                        #dict_tipo_u={'Estudiante':'e','Administrador':'a','Docente':'d','Público':'p'}
                        self.tipo_usuario=obtener_tipo_uusuario(usuario.tipo_u)
                        
                        #self.tipo_usuario='a'
                        print(usuario.tipo_u)
                        print(self.tipo_usuario)
                        #self.tipo_usuario_cadena="Administrador"
                        #print(self.tipo_usuario_cadena,"   ***   es el tipo de usuario cadena")
                        #print("oooooooooooooooooo    ",self.dict_tipo_usuario.get(self.getTipoUsuario))
                        #print(self.loader," loader")

                        if len(self.tipo_usuario)==1:
                            return rx.redirect(f"/index_{self.tipo_usuario}")
                        else:
                            return rx.redirect(f"/")
                    else:
                        print("..no coinciden las contraseñas ",self.username, "   verifique los paswword")
                        self.loader=False
                        self.error=True
                        self.estado=False
                        ruta_perfil:str="Iniciar Secion"
                        #
                    #self.loader=False
                    #return rx.redirect("/login")
                    
                    


                #self.name=lista[0][0]
                
                #print(type(users[0]))
                #usuario=user
                #rint(usuario.name)


                #if True:
                #self.response=response.json()
                self.loader=False
                #return rx.direct('/ins')
                return rx.redirect("/login")
            else:
                print("..no se encontro al usuario ",self.username, "   verifique los credenciales")
                self.loader=False
                self.error=True
                self.estado=False
                self.tipo_usuario='p'
                
                ruta_perfil:str="Iniciar Secion"
                return rx.redirect("/login")
    @rx.var
    def user_invalid(self)->bool:
        return not (re.match(r"[^@]+@[^@]+.[^@]+",self.username)and "example@mail.com")
    
    @rx.var
    def user_invalid_cedula_identidad(self)->bool:
        #return not (self.cedula_identidad.isalnum())
        return  not (self.username.isdigit())
    
    @rx.var
    def user_empty(self)->bool:
        return not self.username.strip()
    
    @rx.var
    def password_empty(self)->bool:
        return not (self.password.strip())
    
    @rx.var
    def validate_fields(self)->bool:
        return(
            self.user_empty
            #or self.user_invalid
            or self.user_invalid_cedula_identidad
            or self.password_empty
        )
    #@rx.var
    def cerrar_sesion_dd(self):
        self.estado=False
        self.ruta_perfil="Iniciar Secion"
        self.tipo_usuario='p'
        self.name="Explorador de Vida"
        self.tipo_usuario_cadena='Autodidacta'

        return rx.redirect("/")
    

        
#@rx.page(route="/login",title="login")
#@template(route="/cert", title="Certificados")

#select_user_by_email_service

def obtener_tipo_uusuario(tipo:str)-> str:
        #dict_tipo_usuario={'e':'Estudiante','a':'Administrador','d':'Docente','p':'Público'}
        
        dict_tipo_u={'Estudiante':'e','Administrador':'a','Docente':'d','Público':'p'}
        if len(tipo)!=1:
            return dict_tipo_u.get(tipo)
        return tipo
# def obtener_tipo_uusuario_cadena(tipo:str):
#         #dict_tipo_usuario={'e':'Estudiante','a':'Administrador','d':'Docente','p':'Público'}
        
#         dict_tipo_u={'e':'Estudiante','a':'Administrador','d':'Docente','d':'Público'}
#         if len(tipo)==1:
#             return dict_tipo_u.get(tipo)
#         return "Autodidacta"

def select_user_by_ci(ci:str):
     engine=connect()
     with Session(engine) as session:
          query=select(Usuario).where(Usuario.username==ci)
          # select * from 
          return session.exec(query).all()

def select_persona_by_ci(ci:str):
     engine=connect()
     with Session(engine) as session:
          query=select(Persona).where(Persona.ci==ci)
          # select * from 
          return session.exec(query).all()
     
def select_estudiante_por_user_id(id_user:str):
     engine=connect()
     with Session(engine) as session:
          query=select(Usuario,Estudiante).where(and_(Usuario.id==Estudiante.usuario_id,Usuario.id==id_user))
          # select * from 
          return session.exec(query).all()
     
def select_administrador_por_user_id(id_user:str):
     engine=connect()
     with Session(engine) as session:
          query=select(Usuario,Administrador).where(Administrador.usuario_id==id_user)
          # select * from 
          return session.exec(query).all()
     
def select_instructor_por_user_id(id_user:str):
     engine=connect()
     with Session(engine) as session:
          query=select(Usuario,Instructor).where(and_(Usuario.id==Instructor.usuario_id,Usuario.id==id_user))
          # select * from 
          return session.exec(query).all()