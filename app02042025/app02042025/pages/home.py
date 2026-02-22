import reflex as rx

def home():
    return rx.box(
        rx.heading("Bienvenido", size="lg"),
        rx.text("Has iniciado sesión correctamente"),
        class_name="container"
    )