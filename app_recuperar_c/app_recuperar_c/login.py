import reflex as rx
from sqlmodel import Session, select
from datetime import datetime
import bcrypt
import re

from .app_recuperar_c import Usuario,engine

class LoginState(rx.State):
    """Estado para el manejo de inicio de sesión."""
    correo: str = ""
    contrasena: str = ""
    mensaje_error: str = ""
    enviando_solicitud: bool = False
    mensaje_proceso: str = ""

    def _validar_formato_correo(self, correo: str) -> bool:
        """Valida el formato del correo electrónico."""
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(patron, correo))

    @rx.event(background=True) 
    async def iniciar_sesion(self):
        """Maneja el proceso de inicio de sesión."""
        async with self:
            self.correo = self.correo.strip()
            self.enviando_solicitud = True
            self.mensaje_proceso = "Verificando credenciales..."

        try:
            # Validar formato del correo
            if not self._validar_formato_correo(self.correo):
                async with self:
                    self.mensaje_error = "Formato de correo inválido"
                    self.enviando_solicitud = False
                return rx.toast.error(f"{self.mensaje_error}")

            with Session(engine) as sesion:
                # Buscar usuario
                statement = select(Usuario).where(Usuario.correo == self.correo)
                usuario = sesion.exec(statement).first()

                if not usuario:
                    async with self:
                        self.mensaje_error = "Credenciales inválidas"
                        self.enviando_solicitud = False
                    return rx.toast.error(f"{self.mensaje_error}")

                # # Verificar contraseña
                # if not bcrypt.checkpw(
                #     self.contrasena.encode('utf-8'), 
                #     usuario.contrasena.encode('utf-8')
                # ):
                if not self.contrasena==usuario.contrasena:
                    async with self:
                        self.mensaje_error = "Credenciales inválidas"
                        self.enviando_solicitud = False
                    return rx.toast.error(f"{self.mensaje_error}")

                # Login exitoso
                async with self:
                    #self.reset()
                    return rx.toast.success("Inicio de sesión exitoso")

        except Exception as e:
            print(f"Error en inicio de sesión: {str(e)}")
            async with self:
                self.mensaje_error = "Error al procesar la solicitud"
                self.enviando_solicitud = False
            return rx.toast.error(f"{self.mensaje_error}")

        finally:
            async with self:
                self.enviando_solicitud = False
                self.mensaje_proceso = ""

def login_form():
    """Formulario de inicio de sesión."""
    return rx.vstack(
        rx.heading("Iniciar Sesión"),
        rx.input(
            placeholder="Correo electrónico",
            on_change=LoginState.set_correo,
            value=LoginState.correo,
            type_="email",
        ),
        rx.input(
            placeholder="Contraseña",
            on_change=LoginState.set_contrasena,
            value=LoginState.contrasena,
            type_="password",
        ),
        rx.button(
            "Iniciar Sesión",
            on_click=LoginState.iniciar_sesion,
            loading=LoginState.enviando_solicitud,
        ),
        rx.text(LoginState.mensaje_proceso),
        spacing="4",
        width="100%",
        max_width="400px",
    )