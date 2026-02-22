import reflex as rx

#from ..pages.inicio import index

from ...views.tabla_curso_publicado import main_table_curso_publicado
from ...backend.backend_curso_publicado import CursoPublicadoState

class SegmentedStateCursos(rx.State):
    control: str = "habilitar"


def vista_cursos_administrador() -> rx.Component:
    return rx.vstack(
                rx.scroll_area(
                    rx.segmented_control.root(
                        rx.segmented_control.item("Habilitar curso", value="habilitar",on_click=CursoPublicadoState.load_entries),
                        rx.segmented_control.item("Cursos abiertos", value="abiertos"),
                        rx.segmented_control.item("Cursos cerrados", value="cerrados"),
                        rx.segmented_control.item("Cursos postergados", value="postergados"),

                        on_change=SegmentedStateCursos.setvar("control"),
                        value=SegmentedStateCursos.control,
                    ),
                    scrollbars="horizontal",
                ),
            rx.cond(
                SegmentedStateCursos.control == "habilitar",
                rx.card(
                    vista_cursos_administrador_habilitar_cursos(),
                    width="100%",
                ),
                rx.cond(
                    SegmentedStateCursos.control == "abiertos",
                    rx.card(
                        vista_cursos_administrador_cursos_abiertos(),
                        width="100%",
                    ),
                    rx.cond(
                        SegmentedStateCursos.control == "cerrados",
                        rx.card(
                            vista_cursos_administrador_cursos_cerrados(),
                            width="100%",
                        ),
                        rx.cond(
                            SegmentedStateCursos.control == "postergados",
                            rx.card(
                                vista_cursos_administrador_cursos_postergados(),
                                width="100%",
                            ),
                            rx.text("Selecciona una opción.")
                        )
                    )
                )
            )
        ),

def vista_cursos_administrador_habilitar_cursos():
    return rx.vstack(
        rx.text("habilitar cursos"),
        main_table_curso_publicado(),
    )
def vista_cursos_administrador_cursos_abiertos():
    return rx.text("vista_cursos_administrador_cursos_abiertos cursos")
def vista_cursos_administrador_cursos_cerrados():
    return rx.text("vista_cursos_administrador_cursos_cerrados cursos")
def vista_cursos_administrador_cursos_postergados():
    return rx.text("vista_cursos_administrador_cursos_postergados cursos")

