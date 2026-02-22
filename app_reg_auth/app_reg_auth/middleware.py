import reflex as rx
from typing import Callable
from .rate_limiter import RateLimiter

rate_limiter = RateLimiter()

class SecurityMiddleware:
    def __init__(self, app: rx.App):
        self.app = app
        
    async def __call__(self, scope, receive, send):
        # Verificar rate limiting
        client_ip = scope.get("client")[0]
        if rate_limiter.is_rate_limited(client_ip):
            return await self._rate_limit_response(send)
            
        # Agregar headers de seguridad
        async def wrapped_send(message):
            if message["type"] == "http.response.start":
                headers = dict(message.get("headers", []))
                headers.update({
                    b"X-Frame-Options": b"DENY",
                    b"X-Content-Type-Options": b"nosniff",
                    b"X-XSS-Protection": b"1; mode=block",
                    b"Strict-Transport-Security": b"max-age=31536000; includeSubDomains",
                })
                message["headers"] = [(k, v) for k, v in headers.items()]
            await send(message)
            
        return await self.app(scope, receive, wrapped_send)