import reflex as rx
from datetime import datetime
import hashlib
import secrets
from typing import Dict, Optional
from app_rec_p.config import TOKEN_EXPIRATION, MAX_ATTEMPTS, ATTEMPT_WINDOW

class PasswordResetState(rx.State):
    email: str = ""
    token: str = ""
    token_created_at: Optional[datetime] = None
    reset_attempts: Dict[str, int] = {}
    last_attempt_time: Dict[str, datetime] = {}
    
    def generate_token(self) -> str:
        """Genera un token seguro"""
        return secrets.token_hex(3)  # 6 caracteres hexadecimales
    
    def is_rate_limited(self) -> bool:
        """Verifica si el usuario ha excedido el límite de intentos"""
        current_time = datetime.now()
        email = self.email
        
        if email in self.last_attempt_time:
            time_diff = current_time - self.last_attempt_time[email]
            if time_diff < ATTEMPT_WINDOW:
                if self.reset_attempts.get(email, 0) >= MAX_ATTEMPTS:
                    return True
            else:
                # Reiniciar contador si ha pasado la ventana de tiempo
                self.reset_attempts[email] = 0
        return False
    
    def hash_password(self, password: str) -> str:
        """Genera un hash seguro de la contraseña"""
        salt = secrets.token_hex(16)
        return hashlib.pbkdf2_hmac(
            'sha256', 
            password.encode(), 
            salt.encode(), 
            100000,
            dklen=128
        ).hex()
    
    async def send_reset_email(self):
        """Maneja el envío del email de recuperación"""
        if not self.email:
            self.error_message = "Por favor ingrese un email"
            return
            
        if self.is_rate_limited():
            self.error_message = "Demasiados intentos. Por favor espere."
            return
            
        # Actualizar contadores de intentos
        self.reset_attempts[self.email] = self.reset_attempts.get(self.email, 0) + 1
        self.last_attempt_time[self.email] = datetime.now()
        
        # Generar nuevo token
        self.token = self.generate_token()
        self.token_created_at = datetime.now()
        
        # Enviar email usando un servicio de email seguro (ejemplo con SendGrid)
        try:
            await self.send_email_with_sendgrid()
            self.success_message = "Email enviado correctamente"
        except Exception as e:
            self.error_message = "Error al enviar el email"
            
    async def validate_token(self, token: str) -> bool:
        """Valida el token y su expiración"""
        if not self.token_created_at:
            return False
            
        time_elapsed = datetime.now() - self.token_created_at
        if time_elapsed > TOKEN_EXPIRATION:
            self.error_message = "El token ha expirado"
            return False
            
        return secrets.compare_digest(token, self.token)