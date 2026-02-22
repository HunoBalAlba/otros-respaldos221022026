import reflex as rx

from ...views.table_usuario import main_table_usuarios
from ...views.table_estudiante import main_table_estudiantes

class SegmentedStateUsuarios(rx.State):
    control: str = "estudiantes"


def vista_usuarios_administrador() -> rx.Component:
    return rx.vstack(
            rx.scroll_area(
                rx.segmented_control.root(
                    rx.segmented_control.item("Estudiantes", value="estudiantes"),
                    rx.segmented_control.item("Instructores", value="instructores"),
                    rx.segmented_control.item("Administradores", value="administradores"),
                    rx.segmented_control.item("Super-Admin", value="super_admin"),
                    rx.segmented_control.item("Personas Sin rol", value="sin_rol"),
                    rx.segmented_control.item("Todos los Usuarios", value="usuarios"),
                    on_change=SegmentedStateUsuarios.setvar("control"),
                    value=SegmentedStateUsuarios.control,
                ),
                scrollbars="horizontal",
            ),
            rx.cond(
                SegmentedStateUsuarios.control == "estudiantes",
                rx.card(
                    vista_usuarios_administrador_estudiantes(),
                    width="100%",
                ),
                rx.cond(
                    SegmentedStateUsuarios.control == "instructores",
                    rx.card(
                        vista_usuarios_administrador_instructores(),
                        width="100%",
                    ),
                    rx.cond(
                        SegmentedStateUsuarios.control == "administradores",
                        rx.card(
                            vista_usuarios_administrador_administradores(),
                            width="100%",
                        ),
                        rx.cond(
                            SegmentedStateUsuarios.control == "super_admin",
                            rx.card(
                                vista_usuarios_administrador_super_admin(),
                                width="100%",
                            ),
                            rx.cond(
                                SegmentedStateUsuarios.control == "sin_rol",
                                rx.card(
                                    vista_usuarios_administrador_personas_sin_rol(),
                                    width="100%",
                                ),
                                rx.cond(
                                    SegmentedStateUsuarios.control == "usuarios",
                                    rx.card(
                                        vista_usuarios_administrador_usuarios(),
                                        width="100%",
                                    ),
                                    rx.text("Selecciona una opción.")
                                )
                            )
                        )
                    )
                )
            )
        ),

#########################################################
def vista_usuarios_administrador_estudiantes() -> rx.Component:
    return rx.vstack(
        rx.text("estudiantes"),
        main_table_estudiantes(),
    )

def vista_usuarios_administrador_instructores() -> rx.Component:
    return rx.text("instructoress")
def vista_usuarios_administrador_administradores() -> rx.Component:
    return rx.text("administradores")
def vista_usuarios_administrador_super_admin() -> rx.Component:
    return rx.text("super-admin")
def vista_usuarios_administrador_personas_sin_rol() -> rx.Component:
    return rx.text("personas sin rol")
def vista_usuarios_administrador_usuarios() -> rx.Component:
    return rx.vstack(
        rx.text("tos los usuarios"),
        main_table_usuarios(),
    )
