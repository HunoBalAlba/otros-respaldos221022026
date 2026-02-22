# #                     nuevo_usuario_temp = UsuarioTemporal(
# #                         nombre_usuario="usuario_temporal",
# #                         correo=self.correo,
# #                         contrasena="temporal",
# #                     )
                    
# #                     sesion.add(nuevo_usuario_temp)
# #                     sesion.commit()
# #                     perona_nueva=Persona(ci=self.correo)
# #                     sesion.add(perona_nueva)
# #                     persona_reciente = sesion.query(Persona).filter(Persona.ci == self.correo).first()
                    
# #                     usuario_reciente = sesion.query(UsuarioTemporal).filter(UsuarioTemporal.correo == self.correo).first()
                    
# #                     usuario_Nuevo=Usuario(confirmado_usuario=usuario_reciente.id, persona_id=persona_reciente.id)
# #                     sesion.add(usuario_Nuevo)
# #                     sesion.commit()




























# # # import reflex as rx
# # # import math
# # # import os
# # # from dotenv import load_dotenv
# # # from datetime import datetime, timedelta
# # # import asyncio

# # # # ... (resto del código anterior sin cambios)

# # # class Estado(rx.State):
# # #     # ... (variables de estado anteriores sin cambios)
    
# # #     @rx.event(background=True)
# # #     async def enviar_token_recuperacion(self):
# # #         """Genera y envía el token de recuperación."""
# # #         async with self:
# # #             self.enviando_correo = True
# # #             self.mensaje_proceso = "Enviando código de verificación..."
# # #             # Iniciar el temporizador cuando se envía el token
# # #             self.time_remaining = timedelta(seconds=TIMER_SECONDS)
# # #             self.is_running = True

# # #         try:
# # #             with Session(engine) as sesion:
# # #                 # ... (código de envío de token sin cambios)
                
# # #                 async with self:
# # #                     self.token_enviado = True
# # #                     self.mensaje_exito = "Token enviado al correo"
# # #                     return Estado.update_timer  # Iniciar el temporizador
                    
# # #         except Exception as e:
# # #             async with self:
# # #                 self.mensaje_error = "Error al enviar correo"
# # #                 self.is_running = False
# # #         finally:
# # #             async with self:
# # #                 self.enviando_correo = False
# # #                 self.mensaje_proceso = ""

# # #     @rx.event(background=True)
# # #     async def update_timer(self):
# # #         """Actualiza el cronómetro cada segundo."""
# # #         async with self:
# # #             if self.is_running:
# # #                 self._task_running = True
            
# # #         while True:
# # #             async with self:
# # #                 if not self.is_running or self.time_remaining.total_seconds() <= 0:
# # #                     self._task_running = False
# # #                     if self.time_remaining.total_seconds() <= 0:
# # #                         self.token_enviado = False  # Reset cuando expira
# # #                         yield rx.toast.warning("¡Código expirado! Solicite uno nuevo.")
# # #                     return
                
# # #                 self.time_remaining -= timedelta(seconds=1)
# # #             await asyncio.sleep(1)

# # # def timer_display():
# # #     return rx.vstack(
# # #         rx.cond(
# # #             Estado.token_enviado,
# # #             rx.fragment(
# # #                 rx.text(f"Código válido por: {Estado.format_time} segundos"),
# # #                 rx.progress(
# # #                     value=Estado.progress_value,
# # #                     color_scheme=Estado.progress_color,
# # #                     width="100%",
# # #                     height="5px",
# # #                 ),
# # #             ),
# # #             rx.text("Ingrese su correo y solicite un código"),
# # #         ),
# # #         spacing="2",
# # #     )

# # # def index():
# # #     return rx.vstack(
# # #         rx.heading("Recuperación de Contraseña"),
        
# # #         # Paso 1: Ingresar correo
# # #         rx.cond(
# # #             ~Estado.token_verificado,
# # #             rx.vstack(
# # #                 rx.input(
# # #                     placeholder="Ingresa tu correo electrónico",
# # #                     on_change=Estado.set_correo,
# # #                     disabled=Estado.token_enviado | Estado.enviando_correo,
# # #                 ),
# # #                 rx.hstack(
# # #                     rx.cond(
# # #                         Estado.enviando_correo,
# # #                         rx.hstack(
# # #                             rx.spinner(),
# # #                             rx.button(
# # #                                 "Enviando...",
# # #                                 disabled=True,
# # #                                 color_scheme="grass",
# # #                             ),
# # #                         ),
# # #                         rx.button(
# # #                             "Enviar código",
# # #                             disabled=Estado.token_enviado,
# # #                             on_click=Estado.enviar_token_recuperacion,
# # #                             color_scheme="grass",
# # #                         ),
# # #                     ),
# # #                 ),
# # #                 timer_display(),  # Agregamos el temporizador aquí
# # #                 rx.cond(
# # #                     Estado.enviando_correo,
# # #                     rx.text(Estado.mensaje_proceso),
# # #                 ),
# # #             ),
# # #         ),

# # #         # ... (resto del código sin cambios)
# # #     )












# # # # def index():
# # # #     return rx.vstack(
# # # #         rx.heading("Recuperación de Contraseña"),
        
# # # #         # Paso 1: Ingresar correo
# # # #         rx.cond(
# # # #             ~Estado.token_verificado,
# # # #             rx.vstack(
# # # #                 rx.input(
# # # #                     placeholder="Ingresa tu correo electrónico",
# # # #                     on_change=Estado.set_correo,
# # # #                     disabled=Estado.token_enviado | Estado.enviando_correo,
# # # #                 ),
# # # #                 rx.hstack(
# # # #                     rx.cond(
# # # #                         Estado.enviando_correo,
# # # #                         rx.hstack(
# # # #                             rx.spinner(),
# # # #                             rx.button(
# # # #                                 "Enviando...",
# # # #                                 disabled=True,
# # # #                                 color_scheme="grass",
# # # #                             ),
# # # #                         ),
# # # #                         rx.button(
# # # #                             "Enviar código",
# # # #                             disabled=Estado.token_enviado,
# # # #                             on_click=Estado.enviar_token_recuperacion,
# # # #                             color_scheme="grass",
# # # #                         ),
# # # #                     ),
# # # #                 ),
# # # #                 rx.cond(
# # # #                     Estado.enviando_correo,
# # # #                     rx.text(Estado.mensaje_proceso, color="blue"),
# # # #                 ),
# # # #             ),
# # # #         ),
# # # #         # ... resto del código ...
# # # #     )









# # # # # @rx.event
# # # # #     async def enviar_token_recuperacion(self):
# # # # #         """Genera y envía el token de recuperación."""
# # # # #         self.enviando_correo = True
# # # # #         try:
# # # # #             with Session(engine) as sesion:
# # # # #                 results = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
# # # # #                 if not results:
# # # # #                     self.mensaje_error = "Correo no encontrado"
# # # # #                     return

# # # # #                 # Generar token
# # # # #                 token = ''.join(random.choices('0123456789', k=6))
# # # # #                 expiracion = datetime.now() + timedelta(minutes=5)

# # # # #                 # Guardar token
# # # # #                 token_recuperacion = TokenRecuperacion(
# # # # #                     usuario_id=results.id,
# # # # #                     token=token,
# # # # #                     fecha_creacion=datetime.now(),
# # # # #                     fecha_expiracion=expiracion,
# # # # #                     usado=False
# # # # #                 )
# # # # #                 sesion.add(token_recuperacion)
# # # # #                 sesion.commit()

# # # # #                 # Enviar correo
# # # # #                 await self.enviar_correo(self.correo, token)
# # # # #                 self.token_enviado = True
# # # # #                 self.tiempo_restante = 300
# # # # #                 self.mensaje_exito = "Token enviado al correo"
                
# # # # #                 # Iniciar temporizador
# # # # #                 return self.actualizar_temporizador

# # # # #         except Exception as e:
# # # # #             self.mensaje_error = f"Error al enviar correo: {str(e)}"
# # # # #         finally:
# # # # #             self.enviando_correo = False











# # # # # # def manejo_de_temporizador():
# # # # # #     return rx.cond(
# # # # # #         Estado.token_enviado & ~Estado.token_verificado,
# # # # # #         rx.vstack(
# # # # # #             rx.progress(
# # # # # #                 value=Estado.tiempo_restante,
# # # # # #                 max=300,
# # # # # #                 width="100%",
# # # # # #                 height="8px",
# # # # # #                 color=rx.cond(
# # # # # #                     Estado.tiempo_restante <= 60,
# # # # # #                     "red",
# # # # # #                     "blue"
# # # # # #                 )
# # # # # #             ),
# # # # # #             rx.text(
# # # # # #                 Estado.texto_temporizador,
# # # # # #                 color=rx.cond(
# # # # # #                     Estado.tiempo_restante <= 60,
# # # # # #                     "red",
# # # # # #                     "inherit"
# # # # # #                 )
# # # # # #             ),
# # # # # #         )
# # # # # #     )












# # # # # # class Estado(rx.State):
# # # # # #     """Estado de la aplicación de recuperación de contraseña."""
# # # # # #     # Variables de estado
# # # # # #     correo: str = ""
# # # # # #     token: str = ""
# # # # # #     nueva_contrasena: str = ""
# # # # # #     confirmar_contrasena: str = ""
# # # # # #     mensaje_error: str = ""
# # # # # #     mensaje_exito: str = ""
# # # # # #     token_enviado: bool = False
# # # # # #     token_verificado: bool = False
# # # # # #     tiempo_restante: int = 300  # 5 minutos en segundos
# # # # # #     enviando_correo: bool = False
# # # # # #     temporizador_activo: bool = False

# # # # # #     @rx.background
# # # # # #     async def actualizar_temporizador(self):
# # # # # #         """Actualiza el temporizador cada segundo."""
# # # # # #         self.temporizador_activo = True
# # # # # #         try:
# # # # # #             while self.tiempo_restante > 0 and not self.token_verificado and self.temporizador_activo:
# # # # # #                 await asyncio.sleep(1)
# # # # # #                 async with self:
# # # # # #                     if self.tiempo_restante <= 0:
# # # # # #                         self.token_enviado = False
# # # # # #                         self.mensaje_error = "El token ha expirado"
# # # # # #                         self.temporizador_activo = False
# # # # # #                         break
# # # # # #                     self.tiempo_restante -= 1
# # # # # #         except Exception as e:
# # # # # #             print(f"Error en temporizador: {str(e)}")
# # # # # #         finally:
# # # # # #             self.temporizador_activo = False

# # # # # #     @rx.event
# # # # # #     async def enviar_token_recuperacion(self):
# # # # # #         """Genera y envía el token de recuperación."""
# # # # # #         self.enviando_correo = True
# # # # # #         try:
# # # # # #             with Session(engine) as sesion:
# # # # # #                 results = sesion.query(Usuario).filter(Usuario.correo == self.correo).first()
# # # # # #                 if not results:
# # # # # #                     self.mensaje_error = "Correo no encontrado"
# # # # # #                     return

# # # # # #                 # Generar token
# # # # # #                 token = ''.join(random.choices('0123456789', k=6))
# # # # # #                 expiracion = datetime.now() + timedelta(minutes=5)

# # # # # #                 # Guardar token
# # # # # #                 token_recuperacion = TokenRecuperacion(
# # # # # #                     usuario_id=results.id,
# # # # # #                     token=token,
# # # # # #                     fecha_creacion=datetime.now(),
# # # # # #                     fecha_expiracion=expiracion,
# # # # # #                     usado=False
# # # # # #                 )
# # # # # #                 sesion.add(token_recuperacion)
# # # # # #                 sesion.commit()

# # # # # #                 # Enviar correo
# # # # # #                 await self.enviar_correo(self.correo, token)
# # # # # #                 self.token_enviado = True
# # # # # #                 self.tiempo_restante = 300
# # # # # #                 self.mensaje_exito = "Token enviado al correo"
                
# # # # # #                 # Iniciar temporizador
# # # # # #                 return self.actualizar_temporizador

# # # # # #         except Exception as e:
# # # # # #             self.mensaje_error = f"Error al enviar correo: {str(e)}"
# # # # # #         finally:
# # # # # #             self.enviando_correo = False

# # # # # #     def reset_state(self):
# # # # # #         """Reinicia el estado."""
# # # # # #         self.correo = ""
# # # # # #         self.token = ""
# # # # # #         self.nueva_contrasena = ""
# # # # # #         self.confirmar_contrasena = ""
# # # # # #         self.mensaje_error = ""
# # # # # #         self.mensaje_exito = ""
# # # # # #         self.token_enviado = False
# # # # # #         self.token_verificado = False
# # # # # #         self.tiempo_restante = 0
# # # # # #         self.enviando_correo = False
# # # # # #         self.temporizador_activo = False



# statement = select(UsuarioTemporal, Usuario).join(Usuario).where(Usuario.confirmado_usuario == UsuarioTemporal.id)
#             results = sesion.exec(statement)
#             for hero, team in results:
#                 print("Hero:", hero, "Team:", team)
#             #usuario = sesion.query(UsuarioTemporal).filter(UsuarioTemporal.correo == self.correo).first()
#             usuario.contrasena = self.nueva_contrasena  # Aquí deberías hashear la contraseña
