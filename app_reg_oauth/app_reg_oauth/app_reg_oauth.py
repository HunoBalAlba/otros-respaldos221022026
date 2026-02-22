"""Welcome to Reflex! This file outlines the steps to create a basic app."""

# import reflex as rx

# from rxconfig import config

import reflex as rx
from .pages.login import login
from .pages.panel_admin import panel_admin
from .pages.inicio import inicio
from .pages.perfil import perfil
from .pages.registro import registro

#from .pages.recuperar_password import recuperar_password

app = rx.App()
app.add_page(inicio,route="/")
app.add_page(login,route="/login")
app.add_page(registro,route="/registro")
app.add_page(panel_admin,route="/panel_admin")
app.add_page(perfil,route="/perfil")

#app.add_page(recuperar_password, route="/recu_p")