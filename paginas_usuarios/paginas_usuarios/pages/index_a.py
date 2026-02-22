import reflex as rx

from ..components.estados_admin_segment_control.cursos_segment_control import vista_cursos_administrador
from ..components.estados_admin_segment_control.usuarios_segment_control import vista_usuarios_administrador
from ..components.estados_admin_segment_control.pagos_segment_control import vista_pagos_administrador
from ..components.estados_admin_segment_control.horarios_segment_control import vista_horarios_administrador
from ..components.estados_admin_segment_control.mas_opciones_segment_control import vista_mas_opciones_administrador

from ..views.navbar_usuarios import  navbar_para_usuarios

from ..backend.backend_paquete import PaqueteState#main_table_paquete_prurba
from ..backend.backend_multimedia_archivos import MultimediaArchivoState

def _tabs_trigger(text: str, icon: str, value: str,on_clik_function:callable):
    return rx.tabs.trigger(
        rx.hstack(
            rx.icon(icon, size=24),
            rx.heading(text, size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        value=value,
        on_click=on_clik_function,
        #on_click=State.load_entries
    )



####################################################################3333

def vista_inicio_administrador() -> rx.Component:
    return rx.text("Bienvenido Administrador")

##################################################################################


############### vamos crear un acceso directo a vista de incriociones a cursos
# def vista_inscripcion_a_curso_administrador() -> rx.Component:
#     return rx.text("Bienvenido Administrador")


def index_a() -> rx.Component:
    return rx.vstack(
        navbar_para_usuarios(),
        rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger("Inicio", "home", value="inicio",on_clik_function=PaqueteState.load_entries),
                _tabs_trigger("Cursos", "shapes", value="cursos",on_clik_function=PaqueteState.load_entries),

                _tabs_trigger("Usuarios", "users", value="usuarios",on_clik_function=PaqueteState.load_entries),
                _tabs_trigger("Pagos", "circle-dollar-sign", value="pagos",on_clik_function=PaqueteState.load_entries),

                _tabs_trigger("Horarios", "calendar-clock", value="horario",on_clik_function=PaqueteState.load_entries),
                _tabs_trigger("Mas opciones", "package-plus", value="mas",on_clik_function=[PaqueteState.load_entries,MultimediaArchivoState.load_entries]),
            ),
            rx.tabs.content(
                vista_inicio_administrador(),
                margin_top="1em",
                value="inicio",
            ),
            rx.tabs.content(
                vista_cursos_administrador(),
                margin_top="1em",
                value="cursos",
            ),


            rx.tabs.content(
                vista_usuarios_administrador(),
                margin_top="1em",
                value="usuarios",
            ),
            rx.tabs.content(
                vista_pagos_administrador(),
                margin_top="1em",
                value="pagos",
            ),


            rx.tabs.content(
                vista_horarios_administrador(),
                margin_top="1em",
                value="horario",
            ),
            rx.tabs.content(
                vista_mas_opciones_administrador(),
                margin_top="1em",
                value="mas",
            ),


            default_value="inicio",
            width="100%",
        ),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em", "5em"],
        padding_y=["1.25em", "1.25em", "2em"],
    )
