# import reflex as rx
# from ..state.recuperar_password import RecuperarPasswordState

# def recuperar_password():
#     return rx.vstack(
#         rx.heading("Recuperar Contraseña"),
        
#         # Formulario para solicitar token
#         rx.cond(
#             ~RecuperarPasswordState.email_sent,
#             rx.form(
#                 rx.vstack(
#                     rx.text("Ingresa tu correo electrónico para recibir el token"),
#                     rx.input(
#                         placeholder="Correo electrónico",
#                         type="email",
#                         value=RecuperarPasswordState.email,
#                         on_change=RecuperarPasswordState.set_email,
#                         required=True,
#                         is_disabled=RecuperarPasswordState.is_loading_email_send,
#                     ),
#                     # Mensajes de email
#                     rx.cond(
#                         RecuperarPasswordState.error_message_email != "",
#                         rx.box(
#                             rx.text(
#                                 RecuperarPasswordState.error_message_email,
#                                 color="red",
#                                 font_weight="bold"
#                             ),
#                             padding="2",
#                             bg="red.100",
#                             border_radius="md",
#                         ),
#                     ),
#                     rx.cond(
#                         RecuperarPasswordState.success_message_email != "",
#                         rx.box(
#                             rx.text(
#                                 RecuperarPasswordState.success_message_email,
#                                 color="green",
#                                 font_weight="bold"
#                             ),
#                             padding="2",
#                             bg="green.100",
#                             border_radius="md",
#                         ),
#                     ),
#                     rx.button(
#                         rx.cond(
#                             RecuperarPasswordState.show_spinner_email,
#                             rx.hstack(
#                                 rx.spinner(size="3"),
#                                 rx.text("Enviando token..."),
#                             ),
#                             "Solicitar token"
#                         ),
#                         type="submit",
#                         is_loading=RecuperarPasswordState.is_loading_email_send,
#                         color_scheme="blue",
#                     ),
#                 ),
#                 on_submit=RecuperarPasswordState.solicitar_reset,
#             ),
#         ),
        
#         # Formulario para validar token
#         rx.cond(
#             RecuperarPasswordState.email_sent,
#             rx.vstack(
#                 rx.text("Ingresa el token recibido"),
#                 rx.hstack(
#                     rx.input(
#                         placeholder="Token recibido",
#                         value=RecuperarPasswordState.token,
#                         on_change=RecuperarPasswordState.set_token,
#                         required=True,
#                         is_disabled=RecuperarPasswordState.is_loading_token_validate,
#                     ),
#                     rx.button(
#                         rx.cond(
#                             RecuperarPasswordState.show_spinner_token,
#                             rx.hstack(
#                                 rx.spinner(size="3"),
#                                 rx.text("Validando..."),
#                             ),
#                             "Validar Token"
#                         ),
#                         on_click=RecuperarPasswordState.validate_token_input(),
#                         #is_loading=RecuperarPasswordState.is_loading_token_validate,
#                         color_scheme="blue",
#                     ),
#                 ),
                
#                 # Mensajes de validación de token
#                 rx.cond(
#                     RecuperarPasswordState.error_message_token != "",
#                     rx.box(
#                         rx.text(
#                             RecuperarPasswordState.error_message_token,
#                             color="red",
#                             font_weight="bold"
#                         ),
#                         padding="2",
#                         bg="red.100",
#                         border_radius="md",
#                     ),
#                 ),
#                 rx.cond(
#                     RecuperarPasswordState.success_message_token != "",
#                     rx.box(
#                         rx.text(
#                             RecuperarPasswordState.success_message_token,
#                             color="green",
#                             font_weight="bold"
#                         ),
#                         padding="2", 
#                         bg="green.100",
#                         border_radius="md",
#                     ),
#                 ),

#                 # Cuenta regresiva con indicador de carga
#                 rx.cond(
#                     RecuperarPasswordState.show_countdown,
#                     rx.box(
#                         rx.hstack(
#                             rx.text(
#                                 "Tiempo restante: ",
#                                 RecuperarPasswordState.format_time,
#                                 color=rx.cond(
#                                     RecuperarPasswordState.token_expiry < 300,
#                                     "orange",
#                                     "green"
#                                 ),
#                                 font_weight="bold",
#                             ),
#                             rx.cond(
#                                 RecuperarPasswordState.is_loading_token_check,
#                                 rx.spinner(size="3", color="blue"),
#                             ),
#                         ),
#                         padding="2",
#                         bg="blue.50",
#                         border_radius="md",
#                         margin_y="2",
#                     ),
#                 ),

#                 # Formulario de cambio de contraseña
#                 rx.cond(
#                     RecuperarPasswordState.show_password_form,
#                     rx.form(
#                         rx.vstack(
#                             rx.input(
#                                 type="password",
#                                 placeholder="Nueva contraseña",
#                                 value=RecuperarPasswordState.new_password,
#                                 on_change=RecuperarPasswordState.set_new_password,
#                                 required=True,
#                                 min_length=8,
#                                 is_disabled=RecuperarPasswordState.is_loading_password_update,
#                             ),
#                             rx.input(
#                                 type="password",
#                                 placeholder="Confirmar contraseña",
#                                 value=RecuperarPasswordState.confirm_password,
#                                 on_change=RecuperarPasswordState.set_confirm_password,
#                                 required=True,
#                                 min_length=8,
#                                 is_disabled=RecuperarPasswordState.is_loading_password_update,
#                             ),
#                             # Mensajes de cambio de contraseña
#                             rx.cond(
#                                 RecuperarPasswordState.error_message_password != "",
#                                 rx.box(
#                                     rx.text(
#                                         RecuperarPasswordState.error_message_password,
#                                         color="red",
#                                         font_weight="bold"
#                                     ),
#                                     padding="2",
#                                     bg="red.100",
#                                     border_radius="md",
#                                 ),
#                             ),
#                             rx.cond(
#                                 RecuperarPasswordState.success_message_password != "",
#                                 rx.box(
#                                     rx.text(
#                                         RecuperarPasswordState.success_message_password,
#                                         color="green",
#                                         font_weight="bold"
#                                     ),
#                                     padding="2",
#                                     bg="green.100",
#                                     border_radius="md",
#                                 ),
#                             ),
#                             rx.button(
#                                 rx.cond(
#                                     RecuperarPasswordState.show_spinner_password,
#                                     rx.hstack(
#                                         rx.spinner(size="3"),
#                                         rx.text("Actualizando..."),
#                                     ),
#                                     "Cambiar contraseña"
#                                 ),
#                                 type="submit",
#                                 is_loading=RecuperarPasswordState.is_loading_password_update,
#                             ),
#                         ),
#                         on_submit=RecuperarPasswordState.update_password,
#                     ),
#                 ),
#             ),
#         ),
        
#         rx.link(
#             "Volver al login",
#             href="/login",
#         ),
        
#         spacing="4",
#         width="100%",
#         max_width="400px",
#         margin="0 auto",
#         padding="2em",
#     )