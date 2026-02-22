import reflex as rx
from ...auth.auth_state import AuthState

def login_form() -> rx.Component:
    """Formulario de login con validación mejorada"""
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Correo electrónico",
                name="email",
                type="email",
                required=True,
                is_disabled=AuthState.is_loading
            ),
            rx.input(
                placeholder="Contraseña",
                name="password",
                type="password",
                required=True,
                min_length=8,
                is_disabled=AuthState.is_loading
            ),
            rx.button(
                "Continuar",
                type="submit",
                width="100%",
                is_loading=AuthState.is_loading,
                loading_text="Verificando..."
            ),
            spacing="3"
        ),
        on_submit=AuthState.login,
        reset_on_submit=False,
        width="100%"
    )