import reflex as rx
from ..auth.auth_state import AuthState

def login_form() -> rx.Component:
    return rx.card(
        rx.form(
            rx.vstack(
                rx.heading("Login", size="3"),
                rx.input(
                    placeholder="Username",
                    name="username",
                    required=True
                ),
                rx.input(
                    placeholder="Password",
                    type="password",
                    name="password",
                    required=True
                ),
                rx.button("Sign In", type="submit"),
                spacing="3"
            ),
            on_submit=AuthState.login,
        ),
        rx.cond(
            AuthState.login_error,
            rx.text(AuthState.login_error, color="red")
        ),
        width="100%",
        max_width="400px"
    )