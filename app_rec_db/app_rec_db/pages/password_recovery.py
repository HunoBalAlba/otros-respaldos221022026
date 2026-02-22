import reflex as rx
from ..states import PasswordRecoveryState
from ..components.forms import password_requirements, timer_component

def password_recovery_page() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.heading("Recuperación de Contraseña", size="9"),
            
            # Paso 1: Email
            rx.cond(
                ~PasswordRecoveryState.token_sent,
                rx.vstack(
                    rx.form(
                        rx.vstack(
                            rx.input(
                                placeholder="Correo electrónico",
                                type_="email",
                                on_change=PasswordRecoveryState.set_email,
                                value=PasswordRecoveryState.email,
                            ),
                        ),
                        rx.button(
                            "Enviar Token",
                            type_="submit",
                            is_loading=PasswordRecoveryState.processing,
                            width="100%",
                        ),
                        on_submit=PasswordRecoveryState.send_token,
                    ),
                ),
            ),
            
            # Paso 2: Verificación de Token
            rx.cond(
                PasswordRecoveryState.token_sent & ~PasswordRecoveryState.token_verified,
                rx.vstack(
                    rx.text("Se ha enviado un token a tu correo"),
                    timer_component(PasswordRecoveryState.timer),
                    rx.form(
                        rx.vstack(
                            rx.input(
                                placeholder="Ingrese el token",
                                type_="number",
                                on_change=PasswordRecoveryState.set_token,
                                value=PasswordRecoveryState.token,
                            ),
                        ),
                        rx.button(
                            "Verificar Token",
                            type_="submit",
                            is_loading=PasswordRecoveryState.processing,
                            width="100%",
                        ),
                        on_submit=PasswordRecoveryState.verify_token,
                    ),
                ),
            ),
            
            # Paso 3: Nueva Contraseña
            rx.cond(
                PasswordRecoveryState.token_verified,
                rx.vstack(
                    password_requirements(),
                    rx.form(
                        rx.vstack(
                            rx.input(
                                placeholder="Nueva contraseña",
                                type_="password",
                                on_change=PasswordRecoveryState.set_new_password,
                                value=PasswordRecoveryState.new_password,
                            ),
                        ),
                        rx.vstack(
                            rx.input(
                                placeholder="Confirmar contraseña",
                                type_="password",
                                on_change=PasswordRecoveryState.set_confirm_password,
                                value=PasswordRecoveryState.confirm_password,
                            ),
                        ),
                        rx.button(
                            "Actualizar Contraseña",
                            type_="submit",
                            is_loading=PasswordRecoveryState.processing,
                            width="100%",
                        ),
                        on_submit=PasswordRecoveryState.update_password,
                    ),
                ),
            ),
            spacing="4",
            width="100%",
            max_width="400px",
            p="4",
        ),
    )

# # Agregar la página a la aplicación
# app = rx.App()
# app.add_page(password_recovery_page)