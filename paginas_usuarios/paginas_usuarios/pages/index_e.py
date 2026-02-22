import reflex as rx

from ..components.estados_estudiante_segment_control.cursos_segment_control import vista_cursos_estudiante

from ..views.navbar_usuarios import  navbar_para_usuarios

def _tabs_trigger(text: str, icon: str, value: str):
    return rx.tabs.trigger(
        rx.hstack(
            rx.icon(icon, size=24),
            rx.heading(text, size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        value=value,
    )



####################################################################3333

def vista_inicio_estudiante() -> rx.Component:
    return rx.text("bienvenido ....estudiante")

##################################################################################


############### vamos crear un acceso directo a vista de incriociones a cursos
def vista_certificados_estudiante() -> rx.Component:
    return rx.text("Mis certificadsos")

def vista_horarios_actual_estudiante() -> rx.Component:
    return rx.text("vista_horarios_actual_estudiante")


def index_e() -> rx.Component:
    return rx.vstack(
        navbar_para_usuarios(),
        rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger("Inicio", "home", value="inicio"),
                _tabs_trigger("Cursos", "shapes", value="cursos"),

                _tabs_trigger("Certificados", "layers", value="certificados"),
                _tabs_trigger("Horarios", "calendar-clock", value="horario"),
            ),
            rx.tabs.content(
                vista_inicio_estudiante(),
                margin_top="1em",
                value="inicio",
            ),
            rx.tabs.content(
                vista_cursos_estudiante(),
                margin_top="1em",
                value="cursos",
            ),

            rx.tabs.content(
                vista_certificados_estudiante(),
                margin_top="1em",
                value="certificados",
            ),
            
            rx.tabs.content(
                vista_horarios_actual_estudiante(),
                margin_top="1em",
                value="horario",
            ),
            
            default_value="inicio",
            width="100%",
        ),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em", "5em"],
        padding_y=["1.25em", "1.25em", "2em"],
    )
