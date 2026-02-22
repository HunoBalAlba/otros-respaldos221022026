import reflex as rx
#from reflex import request
from reflex import request  # Nueva forma en versiones recientes
from jose import JWTError
from datetime import datetime, timedelta
import os
from typing import Optional
import asyncio

class AuthState(rx.State):
    current_user: dict = {}
    error_message: str = ""
    _is_loading: bool = False
    
    @rx.var
    def is_authenticated(self) -> bool:
        """Verifica si hay un usuario autenticado"""
        return bool(self.current_user.get("email"))
    
    @rx.var
    def is_loading(self) -> bool:
        """Estado de carga para formularios"""
        return self._is_loading
    
    async def login(self, form_data: dict):
        """Maneja el proceso de login"""
        self._is_loading = True
        self.error_message = ""
        
        try:
            email = form_data.get("email", "").strip()
            password = form_data.get("password", "")
            
            # Validación básica (en producción usar DB)
            if not email or not password:
                self.error_message = "Todos los campos son requeridos"
                return
            
            # Simulación de verificación (reemplazar con DB real)
            await asyncio.sleep(1)  # Simula delay de red
            
            if email == "admin@example.com" and password == "admin123":
                self.current_user = {
                    "email": email,
                    "role": "admin",
                    "name": "Usuario Demo"
                }
                return rx.redirect("/dashboard")
            else:
                self.error_message = "Credenciales incorrectas"
                
        except Exception as e:
            self.error_message = f"Error en el servidor: {str(e)}"
        finally:
            self._is_loading = False
    
    async def logout(self):
        """Cierra la sesión del usuario"""
        self.current_user = {}
        return rx.redirect("/login")
    
    async def check_auth(self):
        #request = get_request()  # Obtiene el objeto request
        """Verifica autenticación al cargar la página"""
        # En producción, verificar token JWT de cookies
        if not self.is_authenticated and request.path != "/login":
            return rx.redirect("/login")