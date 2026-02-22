import reflex as rx
from ...auth.auth_state import AuthState

def user_table() -> rx.Component:
    return rx.data_table(
        columns=["Username", "Role"],
        data=[{"username": "admin", "role": "admin"}],  # Datos de ejemplo
        pagination=True,
        sort=True
    )