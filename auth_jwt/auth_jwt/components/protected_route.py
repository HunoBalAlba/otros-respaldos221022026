import reflex as rx
from ..auth.auth_state import AuthState

def protected_page(content: rx.Component) -> rx.Component:
    return rx.fragment(
        rx.cond(
            AuthState.is_authenticated,
            content,
            rx.box(
                rx.text("Debes iniciar sesión para ver esta página"),
                rx.link("Ir al login", href="/login"),
            )
            # rx.fragment(
            #     rx.redirect("/login")
            # )
        ),
        on_mount=AuthState.load_token
    )