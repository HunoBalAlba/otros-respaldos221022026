import reflex as rx
from ..auth.jwt_service import create_token, verify_token

class AuthState(rx.State):
    token: str = ""
    current_user: dict = {}
    users: list[dict] = []  # Simulamos "base de datos" en memoria
    
    def login(self, data:dict):
        username=data['username']
        password=data['password']
        # Usuario hardcodeado para demo (sin DB)
        if username == "admin" and password == "admin123":
            self.token = create_token(username)
            print("**********************************")
            self.current_user = {"username": username, "role": "admin"}
            return True
        return False
    
    def load_token(self):
        if token := self.get_local_storage("auth_token"):
            if verify_token(token):
                self.token = token
                self.current_user = {"username": "admin", "role": "admin"}  # Demo
                return True
        return False
    
    def logout(self):
        self.remove_local_storage("auth_token")
        self.token = ""
        self.current_user = {}
        return rx.redirect("/login")