import reflex as rx

def index():
    return rx.vstack(
        rx.heading("Bienvenido a la App Educativa", size="5"),
        rx.link("Registrarse", href="/registro"),
        rx.link("Iniciar Sesión", href="/login"),
        spacing="4"
    )