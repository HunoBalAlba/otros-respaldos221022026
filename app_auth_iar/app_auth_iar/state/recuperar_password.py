# import reflex as rx
# import asyncio
# from datetime import datetime
# from typing import Optional, Dict
# from ..utils.email_sender import EmailSender

# class RecuperarPasswordState(rx.State):
#     """Estado para la recuperación de contraseña."""
#     # Variables de estado básicas
#     email: str = ""
#     token: str = ""
#     new_password: str = ""
#     confirm_password: str = ""
    
#     # Mensajes de estado para cada proceso
#     error_message_email: str = ""  # Error en envío de email
#     error_message_token: str = ""  # Error en validación de token
#     error_message_password: str = ""  # Error en cambio de contraseña
#     success_message_email: str = ""  # Éxito en envío de email
#     success_message_token: str = ""  # Éxito en validación de token
#     success_message_password: str = ""  # Éxito en cambio de contraseña
    
#     # Estados de visibilidad
#     email_sent: bool = False
#     show_countdown: bool = False
#     show_password_form: bool = False
    
#     # Estados de carga para cada proceso
#     is_loading_email_send: bool = False  # Carga de envío de email
#     is_loading_token_validate: bool = False  # Carga de validación de token
#     is_loading_token_check: bool = False  # Carga de verificación de token
#     is_loading_password_update: bool = False  # Carga de actualización de contraseña
    
#     # Estados para spinners específicos
#     show_spinner_email: bool = False  # Spinner para email
#     show_spinner_token: bool = False  # Spinner para token
#     show_spinner_password: bool = False  # Spinner para contraseña
    
#     # Almacenamiento y tiempo
#     token_expiry: int = 0
#     tokens: str = rx.LocalStorage("")

#     #@rx.event
#     async def validate_token_input(self):
#         """Valida el token y muestra el formulario de contraseña."""

#         self.is_loading_token_validate = True
#         self.show_spinner_token = True
#         self.error_message_token = ""
#         self.success_message_token = ""
#         yield

#         try:
#             if not self.token:
#                 print("Debes ingresar un token")
#                 self.error_message_token = "Debes ingresar un token"
#                 self.show_password_form = False
#                 return

#             email = self.validate_token(self.token)
            
#             if not email:
#                 print("Token inválido o expirado")
#                 self.error_message_token = "Token inválido o expirado"
#                 self.show_password_form = False
#                 return
                
#             if email != self.email:
#                 print("Token no corresponde al email")
#                 self.error_message_token = "Token no corresponde al email"
#                 self.show_password_form = False
#                 return

#             self.show_password_form = True
#             print("Token validado correctamente")
#             self.success_message_token = "Token validado correctamente"
#             self.show_countdown = True
#             await self.update_countdown()

#         except Exception as e:
#             print(f"Error al validar el token: {str(e)}")
#             self.error_message_token = f"Error al validar el token: {str(e)}"
#             self.show_password_form = False
            
#         finally:
#             self.is_loading_token_validate = False
#             self.show_spinner_token = False

#     @rx.event
#     async def solicitar_reset(self):
#         """Maneja la solicitud de reset de contraseña."""
#         self.is_loading_email_send = True
#         self.show_spinner_email = True
#         self.error_message_email = ""
#         self.success_message_email = ""
#         yield

#         try:
#             if not self.email:
#                 self.error_message_email = "Debes ingresar un email"
#                 return

#             token = self.generate_token(self.email)
#             email_sender = EmailSender()
#             email_sent = await email_sender.send_reset_email(self.email, token)

#             if email_sent:
#                 self.email_sent = True
#                 self.success_message_email = "Se ha enviado un token a tu correo electrónico"
#                 self.show_countdown = True
#                 self.token_expiry = 1800
                
#                 while self.token_expiry > 0 and self.show_countdown:
#                     await asyncio.sleep(1)
#                     self.token_expiry -= 1
#                     yield
                
#                 if self.show_countdown:
#                     self.show_countdown = False
#                     self.error_message_email = "El token ha expirado"
                
#             else:
#                 self.error_message_email = "Error al enviar el email"
                
#         except Exception as e:
#             self.error_message_email = f"Error en el proceso: {str(e)}"
#         finally:
#             self.is_loading_email_send = False
#             self.show_spinner_email = False

#     @rx.event
#     async def update_password(self):
#         """Actualiza la contraseña y redirige al login."""
#         self.is_loading_password_update = True
#         self.show_spinner_password = True
#         self.error_message_password = ""
#         self.success_message_password = ""
#         yield

#         try:
#             if not self.new_password:
#                 self.error_message_password = "Debes ingresar una nueva contraseña"
#                 return

#             if len(self.new_password) < 8:
#                 self.error_message_password = "La contraseña debe tener al menos 8 caracteres"
#                 return

#             if self.new_password != self.confirm_password:
#                 self.error_message_password = "Las contraseñas no coinciden"
#                 return

#             email = self.validate_token(self.token)
#             if not email or email != self.email:
#                 self.error_message_password = "Token inválido o expirado"
#                 return

#             # Aquí implementarías la actualización en la base de datos
#             # await db.update_user_password(self.email, self.new_password)
            
#             self.invalidate_token(self.token)
#             self.success_message_password = "Contraseña actualizada exitosamente"
#             self.show_countdown = False
#             self.show_password_form = False
            
#             await asyncio.sleep(2)
#             yield rx.redirect("/login")

#         except Exception as e:
#             self.error_message_password = f"Error al actualizar la contraseña: {str(e)}"
#         finally:
#             self.is_loading_password_update = False
#             self.show_spinner_password = False

#     # ... resto de métodos auxiliares sin cambios ...
#     @rx.var
#     def format_time(self) -> str:
#         """Formatea el tiempo restante."""
#         try:
#             minutes = int(self.token_expiry) // 60
#             remaining_seconds = int(self.token_expiry) % 60
#             return f"{minutes:02d}:{remaining_seconds:02d}"
#         except (TypeError, ValueError):
#             return "00:00"

#     def generate_token(self, email: str) -> str:
#         """Genera un token para el email dado."""
#         import secrets
#         import json
        
#         token = secrets.token_hex(16)
#         tokens_dict = json.loads(self.tokens or "{}")
#         tokens_dict[token] = {
#             "email": email,
#             "expiry": (datetime.now().timestamp() + 1800)  # 30 minutos
#         }
#         self.tokens = json.dumps(tokens_dict)
#         return token

#     def validate_token(self, token: str) -> Optional[str]:
#         """Valida un token y retorna el email asociado si es válido."""
#         import json
        
#         try:
#             tokens_dict = json.loads(self.tokens or "{}")
#             if token in tokens_dict:
#                 token_data = tokens_dict[token]
#                 if datetime.now().timestamp() < token_data["expiry"]:
#                     return token_data["email"]
#                 del tokens_dict[token]
#                 self.tokens = json.dumps(tokens_dict)
#         except Exception:
#             pass
#         return None

#     def invalidate_token(self, token: str):
#         """Invalida un token específico."""
#         try:
#             import json
#             tokens_dict = json.loads(self.tokens or "{}")
#             if token in tokens_dict:
#                 del tokens_dict[token]
#                 self.tokens = json.dumps(tokens_dict)
#         except Exception:
#             pass
    
    
#     @rx.event
#     async def update_countdown(self):
#         """Actualiza la cuenta regresiva del token."""
#         self.is_loading_token_check = True
#         yield
        
#         try:
#             if self.token and self.show_countdown:
#                 email = self.validate_token(self.token)
#                 if email:
#                     import json
#                     tokens_dict = json.loads(self.tokens or "{}")
#                     remaining_time = int(tokens_dict[self.token]["expiry"] - datetime.now().timestamp())
#                     if remaining_time > 0:
#                         self.token_expiry = remaining_time
#                     else:
#                         self.show_countdown = False
#                         self.error_message = "El token ha expirado"
#         finally:
#             self.is_loading_token_check = False



