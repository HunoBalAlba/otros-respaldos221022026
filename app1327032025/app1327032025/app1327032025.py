import reflex as rx

#from .backend.backend import State
from .views.email import email_gen_ui
from .views.navbar import navbar
from .views.iniciar_sesion import tabas_inicio_sesion


# #import reflex as rx
# from .pages.registro import registro
# from .pages.login import login
# from .pages.index import index

def index() -> rx.Component:
    return rx.vstack(
        navbar(),
        rx.flex(
            rx.box(tabas_inicio_sesion(), width=["100%", "100%", "100%", "50%"]),
            email_gen_ui(),
            spacing="6",
            width="100%",
            flex_direction=["column", "column", "column", "row"],
        ),
        height="100vh",
        bg=rx.color("accent", 1),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em"],
        padding_y=["1em", "1em", "2em"],
    )


app = rx.App(
    theme=rx.theme(
        appearance="light", has_background=True, radius="large", accent_color="blue"
    ),
)
app.add_page(
    index,
    #on_load=State.load_entries,
    title="Lasin App",
    description="plataforma web de seguimiento academico",
)
# app.add_page(index, route="/")
# app.add_page(registro, route="/registro")
# app.add_page(login, route="/login")
# #app._compile()
