import reflex as rx
from ..components.formularios import recuperar_contrasena
@rx.page(route="/recuperar_c")
def page_recuperar_contrasena():
    return rx.vstack(
        #rx.vstack(
            #rx.heading("recuperar contraseña",size='9'),
            recuperar_contrasena(),
            rx.divider(),
            rx.link(
                "Iniciar sesion",
                href="/login",
            ),
                       
            #spacing="4",
        #),
    )