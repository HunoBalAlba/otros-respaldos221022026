import reflex as rx

#from reflex import ssr
from ...auth.auth_state import AuthState
from ...components.users.user_table import user_table

#@ssr(protected=True)
def dashboard() -> rx.Component:
    return rx.vstack(
        rx.heading(f"Bienvenido {AuthState.current_user.get('username')}"),
        user_table(),
        spacing="4"
    )