import reflex as rx

from ..views.navbar import navbar
from ..components.mensajes.mensaje_bienvenida import mensaje_bienvinida
from ..components.lista_cursos import mostrar_cursos_actuales


def index() -> rx.Component:
    return rx.vstack(
        #navbar(),
        rx.flex(
            rx.box(mensaje_bienvinida(), width=["100%", "100%", "100%", "30%"]),
            rx.box(mostrar_cursos_actuales(), width=["100%", "100%", "100%", "70%"]),
                        
            spacing="6",
            width="100%",
            flex_direction=["column", "column", "column", "row"],
        ),
        #height="100vh",
        bg=rx.color("accent", 1),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em"],
        padding_y=["1em", "1em", "2em"],
    )

