import reflex as rx
from ...auth.auth_state import AuthState

def login_form() -> rx.Component:
    return rx.card(
        rx.form(
            rx.vstack(
                rx.heading("Iniciar Sesión", size="3"),
                rx.input(
                    placeholder="Usuario",
                    name="username",
                    required=True
                ),
                rx.input(
                    placeholder="Contraseña",
                    type="password",
                    name="password",
                    required=True
                ),
                rx.button("Ingresar", type="submit"),
                spacing="3"
            ),
            on_submit=AuthState.login,
            reset_on_submit=True
        ),
        width="100%",
        max_width="400px"
    )