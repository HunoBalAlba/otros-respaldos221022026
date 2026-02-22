from reflex import middleware
from auth.auth_state import AuthState

def auth_middleware():
    @middleware
    async def wrapper(request, next_middleware):
        # Excluir rutas públicas
        if request.path in ["/login", "/"]:
            return await next_middleware(request)
            
        # Verificar autenticación
        if not AuthState.is_authenticated:
            return request.redirect("/login")
            
        return await next_middleware(request)
    
    return wrapper