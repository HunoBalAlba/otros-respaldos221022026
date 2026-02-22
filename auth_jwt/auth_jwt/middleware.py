from reflex import Middleware
from .auth.auth_state import AuthState
from .auth.auth import verify_token

class AuthMiddleware(Middleware):
    def __call__(self, request, next_middleware):
        # Excluir rutas públicas
        if request.path in ["/login", "/"]:
            return next_middleware(request)
            
        # Verificar token para rutas protegidas
        token = request.cookies.get("auth_token")
        if not token or not verify_token(token):
            return request.redirect("/login")
            
        return next_middleware(request)