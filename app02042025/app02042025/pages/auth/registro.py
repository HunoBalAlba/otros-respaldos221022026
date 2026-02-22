import reflex as rx
from ..models.usuario_model import Usuario

from utils.auth import hash_password
from utils.database import get_session

class EstadoRegistro(rx.State):
    nombre: str = ""
    email: str = ""
    contraseña: str = ""
    error: str = ""

    def registrar(self):
        try:
            with get_session() as session:
                usuario = Usuario(
                    nombre=self.nombre,
                    email=self.email,
                    contraseña_hash=hash_password(self.contraseña)
                )
                session.add(usuario)
                session.commit()
                return rx.redirect("/login")
        except Exception as e:
            self.error = f"Error: {str(e)}"

def registro():
    return rx.vstack(
        rx.input(placeholder="Nombre", on_change=EstadoRegistro.set_nombre),
        rx.input(placeholder="Email", type="email", on_change=EstadoRegistro.set_email),
        rx.input(placeholder="Contraseña", type="password", on_change=EstadoRegistro.set_contraseña),
        rx.button("Registrarse", on_click=EstadoRegistro.registrar),
        rx.text(EstadoRegistro.error, color="red")
    )