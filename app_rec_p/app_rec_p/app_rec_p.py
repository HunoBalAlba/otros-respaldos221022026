"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx
from .pages.paginas import recuperar_contrasena

app = rx.App()
app.add_page(recuperar_contrasena, route="/")