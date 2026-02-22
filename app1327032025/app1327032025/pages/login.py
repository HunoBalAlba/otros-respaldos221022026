import reflex as rx
from ..components.componentes import campo_entrada, boton_accion
from ..backend.estado_global import EstadoGlobal

def login():
    return rx.vstack(
        rx.heading("Inicio de Sesión", size="5"),
        campo_entrada("Email", "email", EstadoGlobal.set_email, "Email inválido"),
        campo_entrada("Contraseña", "password", EstadoGlobal.set_contraseña, "Contraseña inválida"),
        boton_accion("Iniciar Sesión", EstadoGlobal.autenticar),
        spacing="4"
    )