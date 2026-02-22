import reflex as rx

#from ..pages.inicio import index


class SegmentedStateCursos(rx.State):
    control: str = "actuales"


def vista_cursos_estudiante() -> rx.Component:
    return rx.vstack(
                rx.scroll_area(
                    rx.segmented_control.root(
                        rx.segmented_control.item("Cursos actuales", value="actuales"),
                        rx.segmented_control.item("Cursos Aprobados", value="aprobados"),
                        
                        on_change=SegmentedStateCursos.setvar("control"),
                        value=SegmentedStateCursos.control,
                    ),
                    scrollbars="horizontal",
                ),
            rx.cond(
                SegmentedStateCursos.control == "actuales",
                rx.vstack(
                    vista_cursos_estudiante_cursos_actuales(),
                    width="100%",
                ),
                rx.cond(
                    SegmentedStateCursos.control == "aprobados",
                    rx.card(
                        vista_cursos_estudiante_cursos_aprobados(),
                        width="100%",
                    ),
                    
                )
            )
        ),

def vista_cursos_estudiante_cursos_actuales():
    return rx.text("habilitar cursos")
def vista_cursos_estudiante_cursos_aprobados():
    return rx.text("vista_cursos_estudiante_cursos_abiertos cursos")
