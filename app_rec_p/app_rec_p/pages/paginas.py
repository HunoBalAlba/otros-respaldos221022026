import reflex as rx
from ..backend.estado import EstadoRecuperacionClave

def recuperar_contrasena():
    return rx.container(
        rx.vstack(
            rx.heading("Recuperar Contraseña", size="5", margin_bottom="4"),
            rx.form(
                rx.vstack(
                    # Paso 1: Ingresar correo
                    rx.input(
                        placeholder="Correo Electrónico",
                        type_="email",
                        value=EstadoRecuperacionClave.correo,
                        on_change=EstadoRecuperacionClave.set_correo,
                        required=True,
                        is_disabled=EstadoRecuperacionClave.enviando_correo,
                    ),
                    rx.hstack(
                        rx.button(
                            "Enviar Código",
                            on_click=EstadoRecuperacionClave.enviar_correo_recuperacion,
                            is_loading=EstadoRecuperacionClave.enviando_correo,
                            is_disabled=EstadoRecuperacionClave.token_enviado,
                            color_scheme="blue",
                        ),
                        rx.cond(
                            EstadoRecuperacionClave.enviando_correo,
                            rx.spinner(size="3", color="blue"),
                        ),
                    ),
                    
                    # Paso 2: Ingresar token y nueva contraseña
                    rx.cond(
                        EstadoRecuperacionClave.token_enviado,
                        rx.vstack(
                            # Temporizador con formato mm:ss
                            rx.hstack(
                                rx.text(
                                    EstadoRecuperacionClave.tiempo_restante,
                                    color=rx.cond(
                                        EstadoRecuperacionClave.tiempo_restante < 60,
                                        "red.500",
                                        "green.500"
                                    ),
                                    font_weight="bold",
                                ),
                                rx.spinner(
                                    size="3",
                                    color=rx.cond(
                                        EstadoRecuperacionClave.tiempo_restante < 60,
                                        "red",
                                        "green"
                                    ),
                                ),
                            ),
                            
                            # Campo token
                            rx.input(
                                placeholder="Ingrese el código de 6 dígitos",
                                type_="number",
                                value=EstadoRecuperacionClave.token,
                                on_change=EstadoRecuperacionClave.set_token,
                                min_="100000",
                                max_="999999",
                                required=True,
                                is_disabled=EstadoRecuperacionClave.validando_token,
                            ),
                            
                            # Campos de contraseña
                            rx.hstack(
                                rx.input(
                                    placeholder="Nueva Contraseña",
                                    type_=rx.cond(
                                        EstadoRecuperacionClave.contrasena_visible,
                                        "text",
                                        "password"
                                    ),
                                    value=EstadoRecuperacionClave.nueva_contrasena,
                                    on_change=EstadoRecuperacionClave.set_nueva_contrasena,
                                    min_length=8,
                                    required=True,
                                    is_disabled=EstadoRecuperacionClave.cambiando_contrasena,
                                ),
                                rx.button(
                                    rx.cond(
                                        EstadoRecuperacionClave.contrasena_visible,
                                        "Ocultar",
                                        "Mostrar"
                                    ),
                                    color_scheme="gray",
                                    variant="ghost",
                                    on_click=EstadoRecuperacionClave.toggle_ver_contrasena,
                                ),
                            ),
                            
                            rx.input(
                                placeholder="Confirmar Contraseña",
                                type_=rx.cond(
                                    EstadoRecuperacionClave.contrasena_visible,
                                    "text",
                                    "password"
                                ),
                                value=EstadoRecuperacionClave.confirmar_contrasena,
                                on_change=EstadoRecuperacionClave.set_confirmar_contrasena,
                                min_length=8,
                                required=True,
                                is_disabled=EstadoRecuperacionClave.cambiando_contrasena,
                            ),
                            
                            # Botón cambiar contraseña
                            rx.hstack(
                                rx.button(
                                    "Cambiar Contraseña",
                                    on_click=EstadoRecuperacionClave.cambiar_contrasena,
                                    is_loading=EstadoRecuperacionClave.cambiando_contrasena,
                                    color_scheme="green",
                                ),
                                rx.cond(
                                    EstadoRecuperacionClave.cambiando_contrasena,
                                    rx.spinner(size="3", color="green"),
                                ),
                            ),
                        ),
                    ),
                    
                    # Mensajes de estado
                    rx.cond(
                        EstadoRecuperacionClave.mensaje_error != "",
                        
                        rx.callout(
                            f"{EstadoRecuperacionClave.mensaje_error}",
                            icon="triangle_alert",
                            color_scheme="red",
                            role="alert",
                        ),
                    ),
                    rx.cond(
                        EstadoRecuperacionClave.mensaje_exito != "",
                        
                        rx.callout(
                            f"{EstadoRecuperacionClave.mensaje_exito}",
                            icon="info",
                            color_scheme="green",
                        ),
                    ),
                ),
                width="100%",
                max_width="400px",
                gap="4",
            ),
            spacing="4",
            align_items="center",
            padding="6",
            border_radius="lg",
            box_shadow="lg",
            #background="white",
        ),
        center_content=True,
        padding="4",
        min_height="100vh",
        #background="gray.50",
    )