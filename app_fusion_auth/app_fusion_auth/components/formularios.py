import reflex as rx
from ..state.estado_auth import EstadoAutenticacion
from ..state.estado_usuarios import EstadoGestionUsuarios
from ..state.recuperar_contrasena import EstadoRecuperacion

def formulario_login():
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="correo electronico",
                id="correo",
                required=True
            ),
            rx.input(
                placeholder="Contraseña",
                id="contrasena",
                type_="password", 
                required=True
            ),
            rx.button(
                "Iniciar Sesión",
                type_="submit",
                width="100%"
            ),
            rx.text(
                EstadoAutenticacion.error_login,
                color="red"
            ),
        ),
        on_submit=lambda form_data: EstadoAutenticacion.login,
    )

def formulario_crear_usuario():
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Nombre de Usuario",
                id="nombre_usuario",
                required=True
            ),
            rx.input(
                placeholder="Correo Electrónico",
                id="email",
                type_="email",
                required=True
            ),
            rx.input(
                placeholder="Contraseña",
                id="contrasena",
                type_="password",
                required=True
            ),
            rx.checkbox(
                "Es Administrador",
                id="es_admin"
            ),
            rx.button(
                "Crear Usuario",
                type_="submit",
                width="100%"
            ),
        ),
        on_submit=lambda form_data: EstadoGestionUsuarios.crear_usuario(form_data),
    )

def formulario_editar_perfil():
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Correo Electrónico",
                value=EstadoAutenticacion.usuario_actual.correo,
                id="email",
                type_="email",
                required=True
            ),
            rx.input(
                placeholder="Nueva Contraseña (opcional)",
                id="nueva_contrasena",
                type_="password"
            ),
            rx.button(
                "Actualizar Perfil",
                type_="submit",
                width="100%"
            ),
        ),
        on_submit=EstadoAutenticacion.actualizar_perfil,
    )

def formulario_registro():
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Nombre Completo",
                id="nombre_completo",
                required=True
            ),
            rx.input(
                placeholder="Nombre de Usuario",
                id="nombre_usuario",
                required=True
            ),
            rx.input(
                placeholder="Correo Electrónico",
                id="email",
                type_="email",
                required=True
            ),
            rx.input(
                placeholder="Contraseña",
                id="contrasena",
                type_="password",
                required=True
            ),
            rx.button(
                "Registrarse",
                type_="submit",
                width="100%"
            ),
            rx.text(
                EstadoAutenticacion.error_registro,
                color="red"
            ),
        ),
        on_submit=EstadoAutenticacion.registro_local,
    )

##################################################################   formularios de decuperacion d e ccontraseñas

def timer_display():
    return rx.vstack(
        rx.cond(
            EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
            rx.fragment(
                rx.text(f"Código válido por: {EstadoRecuperacion.format_time} segundos"),
                rx.progress(
                    value=EstadoRecuperacion.progress_value,
                    color_scheme=EstadoRecuperacion.progress_color,
                    width="100%",
                    height="5px",
                ),
            ),
            rx.fragment(
                rx.cond(
                    ~EstadoRecuperacion.token_enviado,
                    rx.fragment(
                        rx.text("Ingrese su correo y solicite un código"),
                    ),
                ),
                
                
            ),
            
        ),
        spacing="2",
    )

###########################################################################    registro con envio de token a email
def registrar_con_email_autenticado():

    """Página principal de recuperación de contraseña."""
    return rx.vstack(
        #rx.heading("Recuperación de Contraseña"),
        rx.heading("Registrar usuario"),

        # Paso 1: Ingresar correo
        rx.cond(
            True,
            #~EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Ingresa tu correo electrónico",
                    on_change=EstadoRecuperacion.set_correo,
                    disabled=EstadoRecuperacion.token_enviado | EstadoRecuperacion.enviando_correo,
                    value=EstadoRecuperacion.correo
                ),
                rx.hstack(
                    rx.cond(
                        EstadoRecuperacion.enviando_correo,
                        rx.hstack(
                            
                            rx.button(
                                rx.spinner(),
                                "Enviando...",
                                disabled=True,
                                color_scheme="grass",
                            ),
                        ),
                        rx.button(
                            "Enviar código",
                            disabled=EstadoRecuperacion.token_enviado,
                            on_click=EstadoRecuperacion.registrar_enviar_token_verificacion,
                            color_scheme="grass",
                        ),
                    ),
                ),
                timer_display(),  # Agregamos el temporizador aquí
                rx.cond(
                    EstadoRecuperacion.enviando_correo,
                    rx.text(EstadoRecuperacion.mensaje_proceso),
                ),
            ),
        ),

        # Paso 2: Verificar token
        rx.cond(
            True,
            #EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
            rx.hstack(
                #rx.text(EstadoRecuperacion.texto_temporizador),
                # rx.text("aqui va un cronomerto"),
                # timer_display(),
                rx.input(
                    placeholder="Ingresa el código de verificación",
                    on_change=EstadoRecuperacion.set_token,
                    disabled= EstadoRecuperacion.token_verificado |~ EstadoRecuperacion.token_enviado,
                    value=EstadoRecuperacion.token
                    #disabled=EstadoRecuperacion.token_verificado,
                ),

                rx.button(
                    "Verificar código",
                    on_click=EstadoRecuperacion.verificar_token_registro_cuenta,
                    
                    disabled=EstadoRecuperacion.token_verificado | ~EstadoRecuperacion.token_enviado,
                    #disabled=EstadoRecuperacion.token_verificado,
                ),
            ),
        ),

        # Paso 3: Cambiar contraseña
        rx.cond(
            EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Nueva contraseña",
                    on_change=EstadoRecuperacion.set_nueva_contrasena,
                ),
                rx.input(
                    placeholder="Confirmar nueva contraseña",
                    on_change=EstadoRecuperacion.set_confirmar_contrasena,
                ),
                rx.button(
                    "Crear cuenta",
                    on_click=EstadoRecuperacion.crear_contrasena,
                ),
                
            ),
        ),
        # rx.cond(
        #             EstadoRecuperacion.mensaje_exito_cuenta_creada,
        #             rx.fragment(
        #                 rx.toast.success("Felicidades!. Se a creado la cuenta exitosamente")
        #             ),
        #         ),
        # rx.box(
        #     rx.link(
        #         "Olvide mi contraseña!",
        #         href="/login",
        #         on_click=EstadoRecuperacion.reset_state()
        #     ),

        # ),


        width="100%",
        max_width="400px",
        spacing="4",
    )

def recuperar_contrasena():
    """Página principal de recuperación de contraseña."""
    return rx.vstack(
        rx.heading("Recuperación de Contraseña"),
        #rx.heading("Registrar usuario"),

        # Paso 1: Ingresar correo
        rx.cond(
            #True,
            ~EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Ingresa tu correo electrónico",
                    on_change=EstadoRecuperacion.set_correo,
                    disabled=EstadoRecuperacion.token_enviado | EstadoRecuperacion.enviando_correo,
                    value=EstadoRecuperacion.correo
                ),
                rx.hstack(
                    rx.cond(
                        EstadoRecuperacion.enviando_correo,
                        rx.hstack(
                            
                            rx.button(
                                rx.spinner(),
                                "Enviando...",
                                disabled=True,
                                color_scheme="grass",
                            ),
                        ),
                        rx.button(
                            "Enviar código",
                            disabled=EstadoRecuperacion.token_enviado,
                            on_click=EstadoRecuperacion.enviar_token_recuperacion,
                            color_scheme="grass",
                        ),
                    ),
                ),
                timer_display(),  # Agregamos el temporizador aquí
                rx.cond(
                    EstadoRecuperacion.enviando_correo,
                    rx.text(EstadoRecuperacion.mensaje_proceso),
                ),
            ),
        ),

        # Paso 2: Verificar token
        rx.cond(
            #True,
            EstadoRecuperacion.token_enviado & ~EstadoRecuperacion.token_verificado,
            rx.hstack(
                #rx.text(EstadoRecuperacion.texto_temporizador),
                # rx.text("aqui va un cronomerto"),
                # timer_display(),
                rx.input(
                    placeholder="Ingresa el código de verificación",
                    on_change=EstadoRecuperacion.set_token,
                    disabled= EstadoRecuperacion.token_verificado |~ EstadoRecuperacion.token_enviado,
                    value=EstadoRecuperacion.token
                    #disabled=EstadoRecuperacion.token_verificado,
                ),

                rx.button(
                    "Verificar código",
                    on_click=EstadoRecuperacion.verificar_token,
                    
                    disabled=EstadoRecuperacion.token_verificado | ~EstadoRecuperacion.token_enviado,
                    #disabled=EstadoRecuperacion.token_verificado,
                ),
            ),
        ),

        # Paso 3: Cambiar contraseña
        rx.cond(
            EstadoRecuperacion.token_verificado,
            rx.vstack(
                rx.input(
                    placeholder="Nueva contraseña",
                    on_change=EstadoRecuperacion.set_nueva_contrasena,
                ),
                rx.input(
                    placeholder="Confirmar nueva contraseña",
                    on_change=EstadoRecuperacion.set_confirmar_contrasena,
                ),
                rx.button(
                    "Actualizar contraseña",
                    on_click=EstadoRecuperacion.cambiar_contrasena,
                ),
                
            ),
        ),
        
        # rx.box(
        #     rx.cond(
        #         EstadoRecuperacion.mensaje_exito_contrasena_actualizada,
        #         rx.box(rx.toast.provider("Contraseña actualizada exitosamente!."),)
        #     ),
        #     # rx.link(
        #     #     "Crear una cuenta",
        #     #     href="/registrar_c",
        #     #     on_click=EstadoRecuperacion.reset_state()
        #     # ),
        # ),
        


        width="100%",
        max_width="400px",
        spacing="4",
    )

# from .login import login_form

# app = rx.App()
# app.add_page(login_form,route="/")
# app.add_page(recuperar_contrasena,route="/recuperar_c")
# app.add_page(registrar_con_email_autenticado,route="/registrar")
