import reflex as rx
#from ...components.stats_selector import stats_selector_archivos

class SegmentedStateHorarios(rx.State):
    control: str = "horario_a"

def vista_horarios_administrador() -> rx.Component:
    return rx.vstack(
            rx.scroll_area(
                rx.segmented_control.root(
                    rx.segmented_control.item("Horario actual", value="horario_a"),
                    rx.segmented_control.item("Asignar horario", value="asignar_h"),
                    on_change=SegmentedStateHorarios.setvar("control"),
                    value=SegmentedStateHorarios.control,
                ),
                scrollbars="horizontal",
            ),
            rx.cond(
                SegmentedStateHorarios.control == "horario_a",
                rx.card(
                    vista_horario_administrador_horario_actual(),
                    width="100%",
                ),
                rx.cond(
                    SegmentedStateHorarios.control == "asignar_h",
                    rx.card(
                        vista_horario_administrador_asignar_horario(),
                        width="100%",
                    ),
                    rx.text("Selecciona una opción.")
                    
                )
            )
        ),




def vista_horario_administrador_horario_actual() -> rx.Component:
    return rx.text("vista_horario_administrador_horario_actual")
def vista_horario_administrador_asignar_horario() -> rx.Component:
    return rx.vstack(
        rx.text("vista_horario_administrador_asignar_horario"),
        #stats_selector_archivos()
    )

