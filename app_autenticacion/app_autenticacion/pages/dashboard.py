import reflex as rx
from auth.auth_state import AuthState
from components.user.user_profile import user_profile
#from components.user.user_actions import user_actions

def dashboard_content() -> rx.Component:
    """Contenido principal del dashboard"""
    return rx.vstack(
        rx.heading(f"Bienvenido, {AuthState.current_user['email']}", size="lg"),
        rx.text(f"Rol: {AuthState.current_user.get('role', 'usuario')}", color="gray.500"),
        
        # Sección de perfil
        user_profile(),
        
        # Acciones del usuario
        #user_actions(),
        
        # Botón de logout
        rx.button(
            "Cerrar sesión",
            on_click=AuthState.logout,
            color_scheme="red",
            margin_top="2em"
        ),
        spacing="4",
        padding="2em",
        align="center"
    )

# Protege el dashboard con autenticación
dashboard = rx.protected_route(dashboard_content)