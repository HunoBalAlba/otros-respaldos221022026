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
                    rx.table.column_header_cell("Usuario"),
                    rx.table.column_header_cell("Email"),
                    rx.table.column_header_cell("Admin"),
                    rx.table.column_header_cell("Creado"),
                    rx.table.column_header_cell("Acciones"),
                ),
            ),
            rx.table.body(
                rx.foreach(
                    EstadoGestionUsuarios.usuarios,
                    lambda usuario: rx.table.row(
                        rx.table.cell(usuario.nombre_usuario),
                        rx.table.cell(usuario.email),
                        rx.table.cell(str(usuario.es_admin)),
                        #rx.table.cell(usuario.fecha_creacion.strftime("%m/%d/%Y, %H:%M:%S")),
                        #rx.table.cell(usuario.fecha_creacion.strftime("%Y-%m-%d")),
                        rx.table.cell(usuario.fecha_creacion), #now.strftime("%m/%d/%Y, %H:%M:%S")
                        rx.table.cell(
                            rx.button(
                                "Eliminar",
                                color_scheme="red",
                                on_click=lambda: EstadoGestionUsuarios.eliminar_usuario(
                                    usuario.nombre_usuario
                                ),
                            )
                        ),
                    ),
                )
            ),
        ),
    )