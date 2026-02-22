import reflex as rx
from .pages.login import login_page
from .pages.dashboard import dashboard
from .auth.auth_state import AuthState

app = rx.App()

# Páginas públicas
app.add_page(login_page, route="/")

# Páginas protegidas
app.add_page(dashboard, route="/dashboard")

# Middleware de autenticación (alternativa)
app.middleware = [
    lambda request, next_middleware: AuthState.check_auth() or next_middleware(request)
]