import reflex as rx
from ..components.componentes import campo_entrada, boton_accion
from ..backend.estado_global import EstadoGlobal

def registro():
    return rx.vstack(
        rx.heading("Registro", size='5'),
        campo_entrada("Nombre", "text", EstadoGlobal.set_nombre, "Nombre inválido"),
        campo_entrada("Email", "email", EstadoGlobal.set_email, "Email inválido"),
        campo_entrada("Contraseña", "password", EstadoGlobal.set_contraseña, "Contraseña inválida"),
        rx.select(
            ["estudiante", "docente", "administrador"],
            placeholder="Selecciona tu tipo de usuario",
            on_change=EstadoGlobal.set_tipo_usuario
        ),
        boton_accion("Registrarse", EstadoGlobal.registrar),
        spacing="4"
    )