import reflex as rx
from functools import wraps
from typing import Callable
from .state import AuthState

def require_auth(view_func: Callable) -> Callable:
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        return rx.cond(
            AuthState.current_user.is_not_none(),
            view_func(*args, **kwargs),
            rx.redirect("/login")
        )
    return wrapper

@require_auth
def protected_view():
    return rx.vstack(
        rx.heading("Área Protegida"),
        rx.text(f"Bienvenido {AuthState.current_user.username}"),
        rx.button(
            "Cerrar Sesión",
            on_click=AuthState.logout
        )
    )