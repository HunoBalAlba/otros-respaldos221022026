import reflex as rx

from .pages.password_recovery import password_recovery_page

app = rx.App()

# # Agregar actualización del temporizador cada segundo
# @app.add_periodic_callback(period=1.0)
# async def actualizar_temporizador():
#     EstadoToken.actualizar_tiempo()

# Agregar página
app.add_page(password_recovery_page,route="/")