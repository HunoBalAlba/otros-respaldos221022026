import reflex as rx
from ..components.auth.login_form import login_form
#from components.auth.oauth import oauth_providers

def login_page() -> rx.Component:
    """Página de login con diseño profesional"""
    return rx.center(
        rx.vstack(
            rx.image(src="/logo.png", width="150px", height="auto"),
            rx.heading("Inicia Sesión", size="lg"),
            rx.text("Accede a tu cuenta para continuar", color="gray.500"),
            
            # Formulario principal
            login_form(),
            
            # Separador
            rx.divider(),
            
            # Proveedores OAuth (opcional)
            #oauth_providers(),
            
            # Enlaces adicionales
            rx.hstack(
                rx.text("¿No tienes cuenta?"),
                rx.link("Regístrate", href="/register", color="blue.500"),
                spacing="2"
            ),
            spacing="4",
            padding="2em",
            bg="white",
            border_radius="lg",
            box_shadow="lg",
            width="100%",
            max_width="md"
        ),
        height="100vh",
        bg="gray.50"
    )