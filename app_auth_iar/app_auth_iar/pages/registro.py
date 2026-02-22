import reflex as rx
from ..state.estado_auth import EstadoAutenticacion
from ..components.formularios import formulario_registro

from ..config import configuracion

from ..state.react_oauth_google import (
    GoogleOAuthProvider,
    GoogleLogin,
)


def registro():
    return rx.center(
        rx.vstack(
            rx.heading("Registro de Usuario"),
            formulario_registro(),
            rx.divider(),
            rx.text("O registrarse con:"),
            rx.text(f"{configuracion.GOOGLE_CLIENT_ID}"),
            rx.box(
                GoogleOAuthProvider.create(
                    GoogleLogin.create(
                        on_success=EstadoAutenticacion.registro_google
                    ),
                    client_id=configuracion.GOOGLE_CLIENT_ID
                )
            ),
            rx.link(
                "¿Ya tienes cuenta? Inicia sesión",
                href="/login"
            ),
            spacing="4",
            padding="8",
            shadow="lg",
            border_radius="lg",
        ),
    )