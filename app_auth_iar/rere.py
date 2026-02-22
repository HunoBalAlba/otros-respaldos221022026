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
#     error_message: str = ""
#     success_message: str = ""
#     email_sent: bool = False
#     token_expiry: int = 0
#     show_countdown: bool = False
#     show_password_form: bool = False
#     tokens: str = rx.LocalStorage("")
    
#     # Estados de carga separados para cada operación
#     is_loading_email_send: bool = False  # Para envío de email
#     is_loading_token_validate: bool = False  # Para validación inicial del token
#     is_loading_token_check: bool = False  # Para verificación continua del token
#     is_loading_password_update: bool = False  # Para actualización de contraseña

#     @rx.event
#     async def set_token(self, value: str):
#         """Actualiza el valor del token."""
#         self.token = value
#         self.error_message = ""
        
#     @rx.event
#     async def set_email(self, value: str):
#         """Actualiza el valor del email."""
#         self.email = value
#         self.error_message = ""

#     @rx.event
#     async def set_new_password(self, value: str):
#         """Actualiza el valor de la nueva contraseña."""
#         self.new_password = value
#         self.error_message = ""

#     @rx.event
#     async def set_confirm_password(self, value: str):
#         """Actualiza el valor de la confirmación de contraseña."""
#         self.confirm_password = value
#         self.error_message = ""

#     @rx.event
#     async def validate_token_input(self):
#         """Valida el token y muestra el formulario de contraseña."""

#         print("""Valida el token y muestra el formulario de contraseña.""")
#         self.is_loading_token_validate = True
#         self.error_message = ""
#         self.success_message = ""
#         yield

#         try:
#             print("""Valida el token y muestra el formulario de contraseña.""")
#             if not self.token:
#                 print("""Valida el token y muestra     *******   no es un token""")
#                 self.error_message = "Debes ingresar un token *"
#                 self.show_password_form = False
#                 return

#             email = self.validate_token(self.token)
            
#             if not email:
#                 self.error_message = "Token inválido o expirado"
#                 self.show_password_form = False
#                 return
                
#             if email != self.email:
#                 self.error_message = "Token no corresponde al email"
#                 self.show_password_form = False
#                 return

#             self.show_password_form = True
#             self.success_message = "Token validado correctamente"
#             self.show_countdown = True
#             await self.update_countdown()

#         except Exception as e:
#             self.error_message = f"Error al validar el token: {str(e)}"
#             self.show_password_form = False
            
#         finally:
#             self.is_loading_token_validate = False

#     @rx.event
#     async def solicitar_reset(self):
#         """Maneja la solicitud de reset de contraseña."""
#         self.is_loading_email_send = True
#         yield

#         try:
#             if not self.email:
#                 self.error_message = "Debes ingresar un email"
#                 return

#             token = self.generate_token(self.email)
#             email_sender = EmailSender()
#             email_sent = await email_sender.send_reset_email(self.email, token)

#             if email_sent:
#                 self.email_sent = True
#                 self.success_message = "Se ha enviado un token a tu correo electrónico"
#                 self.show_countdown = True
#                 self.token_expiry = 1800  # 30 minutos
                
#                 while self.token_expiry > 0 and self.show_countdown:
#                     await asyncio.sleep(1)
#                     self.token_expiry -= 1
#                     yield
                
#                 if self.show_countdown:  # Solo mostrar si aún está activo
#                     self.show_countdown = False
#                     self.error_message = "El token ha expirado"
                
#             else:
#                 self.error_message = "Error al enviar el email"
                
#         except Exception as e:
#             self.error_message = f"Error en el proceso: {str(e)}"
#         finally:
#             self.is_loading_email_send = False

#     @rx.event
#     async def update_password(self):
#         """Actualiza la contraseña y redirige al login."""
#         self.is_loading_password_update = True
#         yield

#         try:
#             if not self.new_password:
#                 self.error_message = "Debes ingresar una nueva contraseña"
#                 return

#             if len(self.new_password) < 8:
#                 self.error_message = "La contraseña debe tener al menos 8 caracteres"
#                 return

#             if self.new_password != self.confirm_password:
#                 self.error_message = "Las contraseñas no coinciden"
#                 return

#             email = self.validate_token(self.token)
#             if not email or email != self.email:
#                 self.error_message = "Token inválido o expirado"
#                 return

#             # Aquí implementarías la actualización en la base de datos
#             # await db.update_user_password(self.email, self.new_password)
            
#             self.invalidate_token(self.token)
#             self.success_message = "Contraseña actualizada exitosamente"
#             self.show_countdown = False
#             self.show_password_form = False
            
#             await asyncio.sleep(2)
#             yield rx.redirect("/login")

#         except Exception as e:
#             self.error_message = f"Error al actualizar la contraseña: {str(e)}"
#         finally:
#             self.is_loading_password_update = False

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
























# # import reflex as rx
# # from ..state.recuperar_password import RecuperarPasswordState

# # def recuperar_password():
# #     return rx.vstack(
# #         rx.heading("Recuperar Contraseña"),
        
# #         # Formulario para validar token
# #         rx.cond(
# #             RecuperarPasswordState.email_sent,
# #             rx.vstack(
# #                 rx.text("Ingresa el token recibido"),
# #                 rx.hstack(
# #                     rx.input(
# #                         placeholder="Token recibido",
# #                         value=RecuperarPasswordState.token,
# #                         on_change=RecuperarPasswordState.set_token,
# #                         required=True,
# #                         is_disabled=RecuperarPasswordState.is_validating,
# #                     ),
# #                     rx.button(
# #                         rx.cond(
# #                             RecuperarPasswordState.is_validating,
# #                             rx.hstack(
# #                                 rx.spinner(size="sm"),
# #                                 rx.text("Validando..."),
# #                             ),
# #                             "Validar Token"
# #                         ),
# #                         on_click=RecuperarPasswordState.validate_token_input,
# #                         is_loading=RecuperarPasswordState.is_validating,
# #                         color_scheme="blue",
# #                     ),
# #                 ),
                
# #                 # Mensajes de validación
# #                 rx.cond(
# #                     RecuperarPasswordState.error_message != "",
# #                     rx.box(
# #                         rx.text(
# #                             RecuperarPasswordState.error_message,
# #                             color="red",
# #                             font_weight="bold"
# #                         ),
# #                         padding="2",
# #                         bg="red.100",
# #                         border_radius="md",
# #                     ),
# #                 ),
# #                 rx.cond(
# #                     RecuperarPasswordState.success_message != "",
# #                     rx.box(
# #                         rx.text(
# #                             RecuperarPasswordState.success_message,
# #                             color="green",
# #                             font_weight="bold"
# #                         ),
# #                         padding="2", 
# #                         bg="green.100",
# #                         border_radius="md",
# #                     ),
# #                 ),

# #                 # Formulario de cambio de contraseña
# #                 rx.cond(
# #                     RecuperarPasswordState.show_password_form,
# #                     rx.form(
# #                         rx.vstack(
# #                             rx.input(
# #                                 type="password",
# #                                 placeholder="Nueva contraseña",
# #                                 value=RecuperarPasswordState.new_password,
# #                                 on_change=RecuperarPasswordState.set_new_password,
# #                                 required=True,
# #                                 min_length=8,
# #                             ),
# #                             rx.input(
# #                                 type="password",
# #                                 placeholder="Confirmar contraseña",
# #                                 value=RecuperarPasswordState.confirm_password,
# #                                 on_change=RecuperarPasswordState.set_confirm_password,
# #                                 required=True,
# #                                 min_length=8,
# #                             ),
# #                             rx.button(
# #                                 rx.cond(
# #                                     RecuperarPasswordState.is_loading,
# #                                     rx.hstack(
# #                                         rx.spinner(size="sm"),
# #                                         rx.text("Actualizando..."),
# #                                     ),
# #                                     "Cambiar contraseña"
# #                                 ),
# #                                 type="submit",
# #                                 is_loading=RecuperarPasswordState.is_loading,
# #                             ),
# #                         ),
# #                         on_submit=RecuperarPasswordState.update_password,
# #                     ),
# #                 ),
# #             ),
# #         ),
        
# #         spacing="4",
# #         width="100%",
# #         max_width="400px",
# #         margin="0 auto",
# #         padding="2em",
# #     )












# # # # views/recuperar_password.py
# # # import reflex as rx

# # # def recuperar_password():
# # #     return rx.vstack(
# # #         rx.heading("Recuperar Contraseña"),
        
# # #         # Formulario para solicitar token
# # #         rx.cond(
# # #             ~RecuperarPasswordState.email_sent,
# # #             rx.form(
# # #                 rx.vstack(
# # #                     rx.text("Ingresa tu correo electrónico para recibir el token"),
# # #                     rx.input(
# # #                         placeholder="Correo electrónico",
# # #                         type="email",
# # #                         value=RecuperarPasswordState.email,
# # #                         on_change=RecuperarPasswordState.set_email,
# # #                         required=True,
# # #                         is_disabled=RecuperarPasswordState.is_loading,
# # #                     ),
# # #                     rx.button(
# # #                         rx.cond(
# # #                             RecuperarPasswordState.is_loading,
# # #                             rx.hstack(
# # #                                 rx.spinner(),
# # #                                 rx.text("Enviando..."),
# # #                             ),
# # #                             "Solicitar token"
# # #                         ),
# # #                         type="submit",
# # #                         is_loading=RecuperarPasswordState.is_loading,
# # #                     ),
# # #                 ),
# # #                 on_submit=RecuperarPasswordState.solicitar_reset,
# # #             ),
# # #         ),
        
# # #         # Formulario para validar token
# # #         rx.cond(
# # #             RecuperarPasswordState.email_sent,
# # #             rx.vstack(
# # #                 rx.text("Ingresa el token recibido"),
# # #                 rx.hstack(
# # #                     rx.input(
# # #                         placeholder="Token recibido",
# # #                         value=RecuperarPasswordState.token,
# # #                         on_change=RecuperarPasswordState.set_token,
# # #                         required=True,
# # #                         is_disabled=RecuperarPasswordState.is_validating,
# # #                     ),
# # #                     rx.button(
# # #                         rx.cond(
# # #                             RecuperarPasswordState.is_validating,
# # #                             rx.spinner(),
# # #                             "Validar"
# # #                         ),
# # #                         on_click=RecuperarPasswordState.validate_token_input,
# # #                         is_loading=RecuperarPasswordState.is_validating,
# # #                     ),
# # #                 ),
                
# # #                 # Cuenta regresiva
# # #                 rx.cond(
# # #                     RecuperarPasswordState.show_countdown,
# # #                     rx.text(
# # #                         RecuperarPasswordState.format_time,
# # #                         color=rx.cond(
# # #                             RecuperarPasswordState.token_expiry < 300,
# # #                             "orange",
# # #                             "green"
# # #                         ),
# # #                     ),
# # #                 ),

# # #                 # Formulario de cambio de contraseña
# # #                 rx.cond(
# # #                     RecuperarPasswordState.show_password_form,
# # #                     rx.form(
# # #                         rx.vstack(
# # #                             rx.input(
# # #                                 type="password",
# # #                                 placeholder="Nueva contraseña",
# # #                                 value=RecuperarPasswordState.new_password,
# # #                                 on_change=RecuperarPasswordState.set_new_password,
# # #                                 required=True,
# # #                                 min_length=8,
# # #                             ),
# # #                             rx.input(
# # #                                 type="password", 
# # #                                 placeholder="Confirmar contraseña",
# # #                                 value=RecuperarPasswordState.confirm_password,
# # #                                 on_change=RecuperarPasswordState.set_confirm_password,
# # #                                 required=True,
# # #                                 min_length=8,
# # #                             ),
# # #                             rx.button(
# # #                                 rx.cond(
# # #                                     RecuperarPasswordState.is_loading,
# # #                                     rx.hstack(
# # #                                         rx.spinner(),
# # #                                         rx.text("Actualizando..."),
# # #                                     ),
# # #                                     "Cambiar contraseña"
# # #                                 ),
# # #                                 type="submit",
# # #                                 is_loading=RecuperarPasswordState.is_loading,
# # #                             ),
# # #                         ),
# # #                         on_submit=RecuperarPasswordState.update_password,
# # #                     ),
# # #                 ),
# # #             ),
# # #         ),
        
# # #         # Mensajes
# # #         rx.cond(
# # #             RecuperarPasswordState.error_message != "",
# # #             rx.text(
# # #                 RecuperarPasswordState.error_message,
# # #                 color="red",
# # #             ),
# # #         ),
# # #         rx.cond(
# # #             RecuperarPasswordState.success_message != "",
# # #             rx.text(
# # #                 RecuperarPasswordState.success_message,
# # #                 color="green",
# # #             ),
# # #         ),
        
# # #         rx.link(
# # #             "Volver al login",
# # #             href="/login",
# # #         ),
        
# # #         spacing="4",
# # #         width="100%",
# # #         max_width="400px",
# # #         margin="0 auto",
# # #         padding="2em",
# # #     )