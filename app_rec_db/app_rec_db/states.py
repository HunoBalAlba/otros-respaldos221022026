import reflex as rx
from datetime import datetime, timedelta
import re
from .database import get_session
from .models import User, TokenHistory
from .utils.security import generate_token, hash_password
from .utils.email_service import send_reset_email

class PasswordRecoveryState(rx.State):
    """Estado para manejar la recuperación de contraseña."""
    
    email: str = ""
    token: str = ""
    new_password: str = ""
    confirm_password: str = ""
    token_sent: bool = False
    token_verified: bool = False
    timer: int = 900  # 15 minutos en segundos
    show_password: bool = False
    processing: bool = False

    @rx.var
    def password_valid(self) -> bool:
        pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
        return bool(re.match(pattern, self.new_password))

    @rx.var
    def passwords_match(self) -> bool:
        return self.new_password == self.confirm_password

    async def send_token(self):
        """Envía el token de recuperación al email."""
        self.processing = True
        
        session = next(get_session())
        try:
            user = session.query(User).filter(User.email == self.email).first()
            if user:
                token = generate_token()
                expiry = datetime.utcnow() + timedelta(minutes=15)
                
                user.reset_token = token
                user.token_expiry = expiry
                
                token_history = TokenHistory(user_id=user.id, token=token)
                session.add(token_history)
                session.commit()
                
                await send_reset_email(self.email, token)
                self.token_sent = True
                yield rx.toast("Token Enviado", "Revisa tu correo electrónico", "success")
            else:
                yield rx.toast("Error", "Email no encontrado", "error")
        except Exception as e:
            yield rx.toast("Error", str(e), "error")
        finally:
            self.processing = False
            session.close()

    def verify_token(self):
        """Verifica el token ingresado."""
        self.processing = True
        session = next(get_session())
        try:
            user = session.query(User).filter(
                User.email == self.email,
                User.reset_token == self.token,
                User.token_expiry > datetime.utcnow()
            ).first()
            
            if user:
                self.token_verified = True
                return rx.toast("Éxito", "Token verificado correctamente", "success")
            else:
                return rx.toast("Error", "Token inválido o expirado", "error")
        finally:
            self.processing = False
            session.close()

    async def update_password(self):
        """Actualiza la contraseña del usuario."""
        if not self.password_valid:
            yield rx.toast("Error", "La contraseña no cumple con los requisitos", "error")
            return
            
        if not self.passwords_match:
            yield rx.toast("Error", "Las contraseñas no coinciden", "error")
            return
            
        self.processing = True
        session = next(get_session())
        try:
            user = session.query(User).filter(User.email == self.email).first()
            if user:
                user.password = hash_password(self.new_password)
                user.reset_token = None
                user.token_expiry = None
                
                token_history = session.query(TokenHistory).filter(
                    TokenHistory.user_id == user.id,
                    TokenHistory.token == self.token,
                    TokenHistory.is_valid == True
                ).first()
                
                if token_history:
                    token_history.used_at = datetime.utcnow()
                    token_history.is_valid = False
                
                session.commit()
                yield rx.toast("Éxito", "Contraseña actualizada correctamente", "success")
                self.reset_state()
                yield rx.redirect("/login")
        finally:
            self.processing = False
            session.close()

    def reset_state(self):
        """Reinicia el estado."""
        self.email = ""
        self.token = ""
        self.new_password = ""
        self.confirm_password = ""
        self.token_sent = False
        self.token_verified = False
        self.processing = False