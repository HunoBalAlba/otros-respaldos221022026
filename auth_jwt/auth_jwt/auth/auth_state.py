import reflex as rx
from reflex import LocalStorage
from jose import JWTError
from ..models.db_models import User
from ..config import settings
from .auth import create_access_token, verify_token
from typing import Optional

class AuthState(rx.State):
    token:  str = rx.LocalStorage("")
    current_user: Optional[User] = None
    login_error: str = ""
    #_ls : str = rx.LocalStorage("")

    @rx.event
    async def login(self, form_data: dict):
        try:
            user = self._verify_credentials(
                form_data["username"],
                form_data["password"]
            )
            if not user:
                self.login_error = "Invalid credentials"
                return rx.redirect("/login")
            
            access_token = create_access_token(
                data={"sub": user.username}
            )
            print(f"acces token : {access_token}")
            self.token = access_token  # Using LocalStorage var directly
            self.current_user = user
            return rx.redirect("/dashboard")
            
        except Exception as e:
            self.login_error = "Server error"
            return rx.redirect("/login")

    def _verify_credentials(self, username: str, password: str) -> Optional[User]:
        # Implementar lógica real de base de datos
        if username == "admin" and password == "admin123":
            print("credenciales correctas  ",username," passs  ",password)
            return User(
                username=username,
                is_admin=True,
                hashed_password=User.hash_password(password)
            )
        return None

    @rx.event
    async def load_token(self):
        try:
            if not self.token:  # Using LocalStorage var directly
                return rx.redirect("/login")
                
            payload = verify_token(self.token)
            username = payload.get("sub")
            if not username:
                return rx.redirect("/login")
                
            self.current_user = User(username=username)
            
        except Exception:
            self._clear_auth_state()
            return rx.redirect("/login")

    def _clear_auth_state(self):
        self.token = ""
        self.current_user = None
        return rx.remove_local_storage("token")

    @rx.event
    def logout(self):
        self._clear_auth_state()
        return rx.redirect("/login")

    @rx.var
    def is_authenticated(self) -> bool:
        return bool(self.token and self.current_user)
    
    def create_access_token(self, data: dict) -> str:
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(
            minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )
        to_encode.update({"exp": expire})
        return jwt.encode(
            to_encode, 
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM
        )