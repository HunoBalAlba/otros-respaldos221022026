import reflex as rx
from typing import Optional
from datetime import datetime
from .security import SecurityManager
from .session_manager import SessionManager
from .oauth_manager import OAuthManager
from .models import User

class AuthState(rx.State):
    # Managers
    security = SecurityManager()
    session_manager = SessionManager()
    oauth_manager = OAuthManager()
    
    # Estado
    current_user: Optional[User] = None
    error_message: str = ""
    is_loading: bool = False
    csrf_token: str = ""
    
    def on_mount(self):
        self.csrf_token = self.security.generate_csrf_token()
    
    def register_traditional(self, form_data: dict):
        self.is_loading = True
        
        with rx.session() as session:
            # Validar CSRF
            if form_data.get("csrf_token") != self.csrf_token:
                self.error_message = "Token CSRF inválido"
                return
                
            # Validar datos
            if not self._validate_registration(form_data):
                return
                
            # Verificar usuario existente
            if self._user_exists(form_data["email"]):
                self.error_message = "El usuario ya existe"
                return
                
            # Crear usuario
            new_user = User(
                username=form_data["username"],
                email=form_data["email"],
                password=self.security.hash_password(form_data["password"])
            )
            session.add(new_user)
            session.commit()
            
            # Crear sesión
            new_session = self.session_manager.create_session(new_user)
            self.current_user = new_user
            
        self.is_loading = False
    
    def login_traditional(self, form_data: dict):
        self.is_loading = True
        
        with rx.session() as session:
            # Validar CSRF
            if form_data.get("csrf_token") != self.csrf_token:
                self.error_message = "Token CSRF inválido"
                return
                
            user = session.exec(
                User.select().where(User.email == form_data["email"])
            ).first()
            
            if not user or not self.security.verify_password(
                form_data["password"], 
                user.password
            ):
                self.error_message = "Credenciales inválidas"
                return
                
            # Crear sesión
            new_session = self.session_manager.create_session(user)
            self.current_user = user
            
        self.is_loading = False