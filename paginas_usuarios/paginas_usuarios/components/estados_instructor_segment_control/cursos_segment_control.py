import reflex as rx

#from ..pages.inicio import index


class SegmentedStateCursos(rx.State):
    control: str = "actuales"


def vista_cursos_instructor() -> rx.Component:
    return rx.vstack(
                rx.scroll_area(
                    rx.segmented_control.root(
                        rx.segmented_control.item("Cursos actuales", value="actuales"),
                        rx.segmented_control.item("Cursos cerrados", value="cerrados"),
                        
                        on_change=SegmentedStateCursos.setvar("control"),
                        value=SegmentedStateCursos.control,
                    ),
                    scrollbars="horizontal",
                ),
            rx.cond(
                SegmentedStateCursos.control == "actuales",
                rx.vstack(
                    vista_cursos_instructor_cursos_actuales(),
                    width="100%",
                ),
                rx.cond(
                    SegmentedStateCursos.control == "cerrados",
                    rx.card(
                        vista_cursos_instructor_cursos_cerrados(),
                        width="100%",
                    ),
                    
                )
            )
        ),

def vista_cursos_instructor_cursos_actuales():
    return rx.text("habilitar cursos")
def vista_cursos_instructor_cursos_cerrados():
    return rx.text("vista_cursos_estudiante_cursos_abiertos cursos")
