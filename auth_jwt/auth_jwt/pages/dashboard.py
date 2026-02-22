import reflex as rx

from ..components.protected_route import protected_page
from ..auth.auth_state import AuthState

def dashboard_content() -> rx.Component:
    return rx.vstack(
        rx.heading(f"Welcome {AuthState.current_user.username}"),
        rx.button("Logout", on_click=AuthState.logout)
    )

def dashboard() -> rx.Component:
    return protected_page(dashboard_content())