import reflex as rx
from ..state.estado_usuarios import EstadoGestionUsuarios

def tabla_usuarios():
    return rx.vstack(
        rx.hstack(
            rx.input(
                placeholder="Buscar usuarios...",
                value=EstadoGestionUsuarios.consulta_busqueda,
                on_change=EstadoGestionUsuarios.set_consulta_busqueda,
            ),
            rx.button(
                "Buscar",
                on_click=EstadoGestionUsuarios.cargar_usuarios,
            ),
        ),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    rx.table.column_header_cell("tipo Usuario"),
                    rx.table.column_header_cell("correo"),
                    rx.table.column_header_cell("activo"),
                    rx.table.column_header_cell("admin_id"),
                    rx.table.column_header_cell("Acciones"),
                ),
            ),
            rx.table.body(
                rx.foreach(
                    EstadoGestionUsuarios.usuarios,
                    lambda usuario: rx.table.row(
                        rx.table.cell(usuario.tipo_usuario),
                        rx.table.cell(usuario.correo),
                        rx.table.cell(usuario.esta_activo),
                        #rx.table.cell(usuario.fecha_creacion.strftime("%m/%d/%Y, %H:%M:%S")),
                        #rx.table.cell(usuario.fecha_creacion.strftime("%Y-%m-%d")),
                        rx.table.cell(usuario.administrador_id), #now.strftime("%m/%d/%Y, %H:%M:%S")
                        rx.table.cell(
                            rx.button(
                                "Eliminar",
                                color_scheme="red",
                                on_click=lambda: EstadoGestionUsuarios.eliminar_usuario_en_pruebas(
                                    usuario.correo
                                ),
                            )
                        ),
                    ),
                )
            ),
        ),
    )