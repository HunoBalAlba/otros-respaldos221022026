import reflex as rx
from ..state.estado_auth import EstadoAutenticacion
from ..components.formularios import formulario_login
from ..config import configuracion

from ..state.react_oauth_google import (
    GoogleOAuthProvider,
    GoogleLogin,
)

from google.auth.transport import requests
from google.oauth2.id_token import verify_oauth2_token
 
def login():
    return rx.center(
        rx.vstack(
            rx.heading("Iniciar Sesión"),
            formulario_login(),
            rx.divider(),
            rx.text("O continuar con:"),
            rx.box(
                GoogleOAuthProvider.create(
                    GoogleLogin.create(
                        on_success=EstadoAutenticacion.login_google
                    ),
                    client_id=configuracion.GOOGLE_CLIENT_ID
                )
            ),

            
            spacing="4",
        ),
    )