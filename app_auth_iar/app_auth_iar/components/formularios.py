import reflex as rx
from ..state.estado_auth import EstadoAutenticacion
from ..state.estado_usuarios import EstadoGestionUsuarios

def formulario_login():
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Nombre de Usuario",
                id="nombre_usuario",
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
                value=EstadoAutenticacion.usuario_actual.email,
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