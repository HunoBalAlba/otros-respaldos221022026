import reflex as rx
from ..state.estado_auth import EstadoAutenticacion
from ..components.formularios import formulario_editar_perfil

@rx.page(route="/perfil", on_load=EstadoAutenticacion.verificar_auth)
def perfil():
    return rx.vstack(
        rx.heading("Mi Perfil"),
        rx.text(
            f"Usuario: {EstadoAutenticacion.usuario_actual.nombre_usuario}"
        ),
        rx.text(
            f"Email: {EstadoAutenticacion.usuario_actual.email}"
        ),
        rx.text(
            f"Fecha de registro:", # {EstadoAutenticacion.usuario_actual.fecha_creacion.strftime('%Y-%m-%d')}"
        ),
        formulario_editar_perfil(),
        rx.button(
            "Volver al Panel",
            on_click=rx.redirect("/panel"),
        ),
        spacing="4",
        padding="4",
    )