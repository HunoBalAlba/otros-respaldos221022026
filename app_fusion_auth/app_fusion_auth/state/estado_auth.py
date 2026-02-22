import reflex as rx
from typing import Optional
from datetime import datetime, timedelta

from sqlmodel import select,Session
from ..models.modelos_db import Usuario,UsuarioOauth,Persona
from ..utils.autenticacion import crear_token_acceso, verificar_token
from google.oauth2.id_token import verify_oauth2_token
from google.auth.transport import requests

from ..backend.conexion import engine


#from ..config import configuracion
from rxconfig import config
GOOGLE_CLIENT_ID=config.GOOGLE_CLIENT_ID

class EstadoAutenticacion(rx.State):
    """Estado para autenticación y registro."""
    token: str = rx.LocalStorage("")
    usuario_actual: Optional[Usuario] = None
    error_login: str = ""
    error_registro: str = ""

    @rx.event
    async def registro_local(self, datos_formulario: dict):
        """Registro con credenciales locales."""
        try:
            
            with Session(engine) as sesion:
                #print("se ha conectado correctamente ")
                # Verificar si el usuario ya existe
                usuario_existente = sesion.exec(
                    select(Usuario).where(
                        (Usuario.correo == datos_formulario["email"]) #|
                        #(Usuario.nombre_usuario == datos_formulario["nombre_usuario"])
                    )
                ).first()
                #print("verificando si el usuario existe : ...")
                if usuario_existente:
                    self.error_registro = "Usuario o email ya registrado"
                    return
                #print("ingresando a crear usuario")
                # Crear nuevo usuario
                ########################################################################################
                # nuevo_usuario = Usuario(
                #     nombre_completo=datos_formulario["nombre_completo"],
                #     nombre_usuario=datos_formulario["nombre_usuario"],
                #     email=datos_formulario["email"],
                #     contrasena_hash=Usuario.hashear_contrasena(
                #         datos_formulario["contrasena"]
                #     )
                # )

                perona_nueva=Persona(ci=datos_formulario["email"],
                                     nombres=datos_formulario["nombre_completo"],
                                     paterno="Paterno",
                                     materno="Materno",
                                     genero="Sin definir")
                sesion.add(perona_nueva)
                sesion.commit()
                persona_reciente = sesion.query(Persona).filter(Persona.ci == datos_formulario["email"]).first()
                    
                    
                usuario_Nuevo=Usuario(tipo_usuario="Estudiante", 
                                      persona_id=persona_reciente.id,
                                      correo=datos_formulario["email"],
                                      contrasena=Usuario.hashear_contrasena(
                                            datos_formulario["contrasena"]
                                        ),
                                      esta_activo=True
                                      
                                      )
                sesion.add(usuario_Nuevo)
                sesion.commit()

                    # asignando id de quien modifico el tipo de usuario

                usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == datos_formulario["email"]).first()
                usuario_reciente.administrador_id=usuario_reciente.id



                uuu=usuario_reciente
                ###########################################################################################
                sesion.add(usuario_reciente)
                sesion.commit()
                sesion.refresh(usuario_reciente)
                #print("se ha adicionado un usuario")
                
                # Iniciar sesión automáticamente
                self.token = crear_token_acceso(
                    #{"sub": usuario_reciente.nombre_usuario} #datos_formulario["nombre_completo"]
                    {"sub": uuu.correo} 
                )
                self.usuario_actual = uuu
                return rx.redirect("/panel")
                
        except Exception as e:
            #print("rrrrrrrrrrrrrrrrrrrrrrrrrrrr       ",str(e))
            self.error_registro = f"Error en el registro: {str(e)}"

    @rx.event
    async def registro_google(self, token_id: dict):
        """Registro con Google OAuth."""
        try:
            info = verify_oauth2_token(
                token_id["credential"],
                requests.Request(),
                GOOGLE_CLIENT_ID
            )
            #print("                    info         ")
            #print(str(info))
            
            with Session(engine) as sesion:
                # Verificar si el usuario ya existe
                lista_usuario_oauthh = sesion.exec(
                    select(UsuarioOauth,Usuario).join(Usuario).where(
                        (UsuarioOauth.auth_google_id == info["sub"]) |
                        (Usuario.correo == info["email"])
                    )
                ).all()
                uuu:Usuario
                u_oo:UsuarioOauth

                #print("................................................")
                #print(lista_usuario_oauthh)
                #print(str(lista_usuario_oauthh))
                #print("................................................")
                if lista_usuario_oauthh:
                    #print("por verdad")
                    for u_oauth, uu in lista_usuario_oauthh:
                        uuu=uu
                        u_oo=u_oauth
                        #print("UUUssuario oauth :", u_oauth, "usuario:", uu)
                    if not u_oo.auth_google_id:
                        # Vincular cuenta existente con Google
                        #print("    Vincular cuenta existente con Google  ++++++++++++++++++++++ ")
                        u_oo.auth_google_id = info["sub"]
                        sesion.add(u_oo)
                        #usuario.foto_perfil = info.get("picture")
                        sesion.commit()
                else:
                    #print("Crear nuevo usuario+++++++++++++++  por falso  +++++++++++++++++")
                    # Crear nuevo usuario
                        #################
                    perona_nueva=Persona(ci=info["email"],
                                        nombres=info["email"].split("@")[0],
                                        paterno="Paterno",
                                        materno="Materno",
                                        genero="Sin definir")
                    sesion.add(perona_nueva)
                    sesion.commit()
                    persona_reciente = sesion.query(Persona).filter(Persona.ci == info["email"]).first()
                        
                        
                    usuario_Nuevo=Usuario(tipo_usuario="Estudiante", 
                                        persona_id=persona_reciente.id,
                                        correo=info["email"],
                                        contrasena="",
                                        esta_activo=True
                                        
                                        )
                    
                    sesion.add(usuario_Nuevo)
                    sesion.commit()

                        # asignando id de quien modifico el tipo de usuario

                    usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == info["email"]).first()
                    usuario_reciente.administrador_id=usuario_reciente.id
                    #####################
                    u_oo = UsuarioOauth(
                        usuario_id=usuario_reciente.id,
                        nombre_completo=info.get("name"),
                        #nombre_usuario=info["email"].split("@")[0],
                        #email=info["email"],
                        auth_google_id=info["sub"],
                        fecha_creacion=datetime.now()
                        #foto_perfil=info.get("picture")
                    )
                    
                    uuu=usuario_reciente
                    sesion.add(usuario_reciente)
                    sesion.add(u_oo)
                    sesion.commit()
                    sesion.refresh(usuario_reciente)


                #######################   eparando usuarios  ##########

                    # for u_oauth, uu in usuario_oauth:
                    #     uuu=uu
                    #     u_oo=u_oauth
                    #     print("     ------         Usuario oauth :", u_oauth, "usuario:", uu)

                self.token = crear_token_acceso(
                    {"sub": uuu.correo}
                )
                self.usuario_actual = uuu
                return rx.redirect("/panel")
                
        except Exception as e:
            #print("-------------**********************************************************-------")
            #print(str(e))
            #print("------------**********************************************************--------")
            self.error_registro = f"Error en registro con Google: {str(e)}"
            return rx.redirect("/registro")
        ###########################################################################################
    
    @rx.var
    def esta_autenticado(self) -> bool:
        return bool(self.token and self.usuario_actual)

    # @rx.event
    # async def login(self, form_data:dict):
    #     try:
    #         nombre_usuario=form_data["nombre_usuario"],
    #         contrasena=form_data["contrasena"]
    #         # with rx.session() as sesion:
    #         #     usuario = sesion.exec(
    #         #         select(Usuario).where(Usuario.nombre_usuario == nombre_usuario)
    #         #     ).first()
                
    #         if contrasena=="admin123":
    #                 self.token = crear_token_acceso(
    #                     {"sub": "hugo"}
    #                 )
    #                 self.usuario_actual = Usuario(nombre_usuario="hugo")
    #                 return rx.redirect("/panel")
    #         else:
    #                 self.error_login = "Credenciales inválidas"
    #                 return rx.redirect("/login")
    #     except Exception as e:
    #         self.error_login = "Error del servidor"
    #         return rx.redirect("/login")
    
    @rx.event
    async def login(self, form_data:dict):
        try:
            correo=form_data["correo"],
            contrasena=form_data["contrasena"]
            with Session(engine) as sesion:
                usuario = sesion.exec(
                    select(Usuario).where(Usuario.correo == correo)
                ).first()
                
                if usuario and usuario.verificar_contrasena(contrasena):
                    self.token = crear_token_acceso(
                        {"sub": usuario.correo}
                    )
                    self.usuario_actual = usuario
                    return rx.redirect("/panel")
                else:
                    self.error_login = "Credenciales inválidas"
                    return rx.redirect("/login")
        except Exception as e:
            #print("**************************************************                 Error del servidor")
            #print(str(e))
            self.error_login = "Error del servidor"
            return rx.redirect("/login")

    @rx.event
    async def login_google(self, token_id: dict):
        try:
            info = verify_oauth2_token(
                token_id["credential"],
                requests.Request(),
                GOOGLE_CLIENT_ID
            )
            

            with Session(engine) as sesion:
                ###############
                lista_usuario_oauthh = sesion.exec(
                    select(UsuarioOauth,Usuario).join(Usuario).where(
                        (UsuarioOauth.auth_google_id == info["sub"]) |
                        (Usuario.correo == info["email"])
                    )
                ).all()
            #################
                # usuario_oauth = sesion.exec(
                #     select(UsuarioOauth).where(
                #         UsuarioOauth.auth_google_id == info["sub"]
                #     )
                # ).first()
                #uuu:Usuario
                #uuu=usuario_oauth
                if not lista_usuario_oauthh:
                    #####################################################
                    perona_nueva=Persona(ci=info["email"],
                                        nombres=info["email"].split("@")[0],
                                        paterno="Paterno",
                                        materno="Materno",
                                        genero="Sin definir")
                    sesion.add(perona_nueva)
                    persona_reciente = sesion.query(Persona).filter(Persona.ci == info["email"]).first()
                        
                        
                    usuario_Nuevo=Usuario(tipo_usuario="Estudiante", 
                                        persona_id=persona_reciente.id,
                                        correo=info["email"],
                                        contrasena="",
                                        esta_activo=True
                                        
                                        )
                    sesion.add(usuario_Nuevo)
                    sesion.commit()

                        # asignando id de quien modifico el tipo de usuario

                    usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == info["email"]).first()
                    usuario_reciente.administrador_id=usuario_reciente.id

                    ###################################################33
                    usuario_oauth_n = UsuarioOauth(
                        usuario_id=usuario_reciente.id,
                        nombre_completo=info["email"].split("@")[0],
                        #email=info["email"],
                        auth_google_id=info["sub"],
                        fecha_creacion=datetime.now()
                    )
                    
                    sesion.add(usuario_reciente)
                    sesion.add(usuario_oauth_n)
                    sesion.commit()
                    sesion.refresh(usuario_reciente)
                ####################

                # Verificar si el usuario ya existe
                lista_usuario_oauthh = sesion.exec(
                    select(UsuarioOauth,Usuario).join(Usuario).where(
                        (UsuarioOauth.auth_google_id == info["sub"]) |
                        (Usuario.correo == info["email"])
                    )
                )
                uuu:Usuario
                u_oo:UsuarioOauth
                #print("................aaaaaaaaaaaaaaaaaaaaaaaaaaa................................")
                #print(lista_usuario_oauthh)
                #print(".........................aaaaaaaaaaaaaaaaaaaaaaaaaaa.......................")
                if lista_usuario_oauthh:
                    
                    for u_oauth, uu in lista_usuario_oauthh:
                        uuu=uu
                        u_oo=u_oauth
                        #print("UUUssuario oauth :", u_oauth, "usuario:", uu)
                #########################
                self.token = crear_token_acceso(
                    {"sub": uuu.correo}
                )
                #print("el token guardado en el cliente")
                #print(self.token)
                #print("----------------------------------------------")
                self.usuario_actual = uuu
                return rx.redirect("/panel")
                
        except Exception as e:
            #print("--------------------")
            #print(str(e))
            #print("--------------------")
            
            self.error_login = "Error en autenticación con Google"
            return rx.redirect("/login")

    @rx.event
    async def cerrar_sesion(self):
        self.token = ""
        self.usuario_actual = None
        return rx.redirect("/login")

    @rx.event
    async def verificar_auth(self):
        if not self.esta_autenticado:
            return rx.redirect("/login")
    @rx.event
    async def actualizar_perfil(self):
        return rx.redirect("/login")
    