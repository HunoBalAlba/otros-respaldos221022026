import reflex as rx
from .pages.login import login
from .pages.panel_admin import panel_admin
from .pages.inicio import inicio
from .pages.perfil import perfil
from .pages.registro import registro

#from .pages.recuperar_password import recuperar_password
from .pages.recuperar_contrasena import page_recuperar_contrasena
from .pages.crear_cuenta_token_email import page_registrar_email_token

# app = rx.App()
# app.add_page(login_form,route="/")
# app.add_page(recuperar_contrasena,route="/recuperar_c")
# app.add_page(registrar_con_email_autenticado,route="/registrar")

app = rx.App()
app.add_page(inicio,route="/")
app.add_page(login,route="/login")
app.add_page(registro,route="/registro")
app.add_page(panel_admin,route="/panel_admin")
app.add_page(perfil,route="/perfil")

app.add_page(page_recuperar_contrasena)
app.add_page(page_registrar_email_token)



















# """Welcome to Reflex! This file outlines the steps to create a basic app."""

# import reflex as rx

# from rxconfig import config


# class State(rx.State):
#     """The app state."""

#     ...


# def index() -> rx.Component:
#     # Welcome Page (Index)
#     return rx.container(
#         rx.color_mode.button(position="top-right"),
#         rx.vstack(
#             rx.heading("Welcome to Reflex!", size="9"),
#             rx.text(
#                 "Get started by editing ",
#                 rx.code(f"{config.app_name}/{config.app_name}.py"),
#                 size="5",
#             ),
#             rx.link(
#                 rx.button("Check out our docs!"),
#                 href="https://reflex.dev/docs/getting-started/introduction/",
#                 is_external=True,
#             ),
#             spacing="5",
#             justify="center",
#             min_height="85vh",
#         ),
#         rx.logo(),
#     )


# app = rx.App()
# app.add_page(index)
