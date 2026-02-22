import reflex as rx
from ...auth.auth_state import AuthState

def user_profile() -> rx.Component:
    """Muestra la información del usuario"""
    return rx.card(
        rx.vstack(
            rx.avatar(
                name=AuthState.current_user.get("name", "U"),
                size="xl"
            ),
            rx.heading(AuthState.current_user.get("name", "Usuario"), size="md"),
            rx.text(AuthState.current_user["email"], color="gray.500"),
            spacing="3",
            align="center"
        ),
        width="100%",
        variant="ghost"
    )