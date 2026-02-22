import reflex as rx
from .middleware import SecurityMiddleware
from .state import AuthState

app = rx.App(
    state=AuthState,
    middleware=[SecurityMiddleware]
)

# Agregar páginas
app.add_page(login)
app.add_page(register)
app.add_page(protected_view)