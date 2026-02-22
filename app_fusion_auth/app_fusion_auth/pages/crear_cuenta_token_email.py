import reflex as rx
from ..components.formularios import registrar_con_email_autenticado
@rx.page(route="/registrar_c")
def page_registrar_email_token():
    return rx.center(
        rx.vstack(
            #rx.heading("Crear cuenta",size='9'),
            registrar_con_email_autenticado(),
            rx.divider(),
            rx.link(
                "Iniciar sesion",
                href="/login",
            ),
            
            
            
            spacing="4",
        ),
    )