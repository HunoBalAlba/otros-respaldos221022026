import reflex as rx
from typing import Optional

from sqlmodel import select,Session
from ..models.modelos_db import Usuario
from ..utils.autenticacion import crear_token_acceso, verificar_token
from google.oauth2.id_token import verify_oauth2_token
from google.auth.transport import requests

from ..backend.conexion import engine


from ..config import configuracion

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
                print("se ha conectado correctamente ")
                # Verificar si el usuario ya existe
                usuario_existente = sesion.exec(
                    select(Usuario).where(
                        (Usuario.email == datos_formulario["email"]) |
                        (Usuario.nombre_usuario == datos_formulario["nombre_usuario"])
                    )
                ).first()
                print("verificando si el usuario existe : ...")
                if usuario_existente:
                    self.error_registro = "Usuario o email ya registrado"
                    return
                print("ingresando a crear usuario")
                # Crear nuevo usuario
                nuevo_usuario = Usuario(
                    nombre_completo=datos_formulario["nombre_completo"],
                    nombre_usuario=datos_formulario["nombre_usuario"],
                    email=datos_formulario["email"],
                    contrasena_hash=Usuario.hashear_contrasena(
                        datos_formulario["contrasena"]
                    )
                )
                sesion.add(nuevo_usuario)
                sesion.commit()
                print("se ha adicionado un usuario")
                
                # Iniciar sesión automáticamente
                self.token = crear_token_acceso(
                    {"sub": nuevo_usuario.nombre_usuario}
                )
                self.usuario_actual = nuevo_usuario
                return rx.redirect("/panel")
                
        except Exception as e:
            self.error_registro = f"Error en el registro: {str(e)}"

    @rx.event
    async def registro_google(self, token_id: dict):
        """Registro con Google OAuth."""
        try:
            info = verify_oauth2_token(
                token_id["credential"],
                requests.Request(),
                configuracion.GOOGLE_CLIENT_ID
            )
            
            with Session(engine) as sesion:
                # Verificar si el usuario ya existe
                usuario = sesion.exec(
                    select(Usuario).where(
                        (Usuario.auth_google_id == info["sub"]) |
                        (Usuario.email == info["email"])
                    )
                ).first()
                
                if usuario:
                    if not usuario.auth_google_id:
                        # Vincular cuenta existente con Google
                        usuario.auth_google_id = info["sub"]
                        usuario.foto_perfil = info.get("picture")
                        sesion.commit()
                else:
                    # Crear nuevo usuario
                    usuario = Usuario(
                        nombre_completo=info.get("name"),
                        nombre_usuario=info["email"].split("@")[0],
                        email=info["email"],
                        auth_google_id=info["sub"],
                        foto_perfil=info.get("picture")
                    )
                    sesion.add(usuario)
                    sesion.commit()
                
                self.token = crear_token_acceso(
                    {"sub": usuario.nombre_usuario}
                )
                self.usuario_actual = usuario
                return rx.redirect("/panel")
                
        except Exception as e:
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
            nombre_usuario=form_data["nombre_usuario"],
            contrasena=form_data["contrasena"]
            with Session(engine) as sesion:
                usuario = sesion.exec(
                    select(Usuario).where(Usuario.nombre_usuario == nombre_usuario)
                ).first()
                
                if usuario and usuario.verificar_contrasena(contrasena):
                    self.token = crear_token_acceso(
                        {"sub": usuario.nombre_usuario}
                    )
                    self.usuario_actual = usuario
                    return rx.redirect("/panel")
                else:
                    self.error_login = "Credenciales inválidas"
                    return rx.redirect("/login")
        except Exception as e:
            self.error_login = "Error del servidor"
            return rx.redirect("/login")

    @rx.event
    async def login_google(self, token_id: dict):
        try:
            info = verify_oauth2_token(
                token_id["credential"],
                requests.Request(),
                configuracion.GOOGLE_CLIENT_ID
            )
            
            with Session(engine) as sesion:
                usuario = sesion.exec(
                    select(Usuario).where(
                        Usuario.auth_google_id == info["sub"]
                    )
                ).first()
                
                if not usuario:
                    usuario = Usuario(
                        nombre_usuario=info["email"].split("@")[0],
                        email=info["email"],
                        auth_google_id=info["sub"],
                        contrasena_hash="",
                    )
                    sesion.add(usuario)
                    sesion.commit()
                
                self.token = crear_token_acceso(
                    {"sub": usuario.nombre_usuario}
                )
                self.usuario_actual = usuario
                return rx.redirect("/panel")
                
        except Exception as e:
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
    