import reflex as rx
#from ..backend.backend import State
#from ..components.stats_selector import stats_selector
from ..components.reportes_selector import reportes_selector
#from ..views.tabla_usuarios import main_table
from ..views.tabla_certificados_estudiante import main_table_certificados_estudiante
from ..views.stats import stats_ui


from ..views.card_lista_por_tipos_de_usuarios import mostrar_todos_los_usuarios_por_tipo
from ..views.card_lista_de_cobros_de_curso_por_administrador import mostrar_todos_los_pagos_por_tipo

from ..views.card_lista_cursos_por_mes import  mostrar_todos_los_cursos_por_mes

class ReportesState(rx.State):
    stats_view: str = "age_salary"
    radar_toggle: bool = False
    area_toggle: bool = False

    def toggle_radarchart(self):
        self.radar_toggle = not self.radar_toggle

    def toggle_areachart(self):
        self.area_toggle = not self.area_toggle

def reportes_ui() -> rx.Component:
    return rx.flex(
        rx.scroll_area(
            #stats_selector(),
            reportes_selector(),
            scrollbars="vertical",
            width=["100%", "100%", "100%", "55%"],
            height=["100%", "100%", "100%", "calc(100vh - 300px)"],
            type="always",
        ),
        rx.vstack(
            rx.cond(
                True,
                rx.vstack(
                    main_table_certificados_estudiante(),
                ),
            ),
            #main_table(),
            width="100%",
            justify="center",
            padding_x=["0em", "0em", "0em", "0em", "6em"],
        ),
        flex_direction=["column-reverse", "column-reverse", "column-reverse", "row"],
        spacing="9",
        width="100%",
    )


def tabs_reportes_admin()->rx.Component:
    return rx.flex(
        rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger_reporte("Usuarios", "table-2", value="table"),
                _tabs_trigger_reporte("Cursos", "bar-chart-3", value="stats"),
                _tabs_trigger_reporte("Pagos", "bar-chart-3", value="pagos"),
            ),
            rx.tabs.content(
                #acordion_inscripcion_usuario(),
                #main_table(),
                #tablas_ui_entidades(),
                #panel_administrador(),
                #rx.text("USUARIOS"),
                #seleccionar_usuarios(),
                #main_table(),
                mostrar_todos_los_usuarios_por_tipo(),
                margin_top="1em",
                value="table",
            ),
            rx.tabs.content(
                #stats_ui(),
                #reportes_ui(),
                #rx.text("CURSOS"),
                mostrar_todos_los_cursos_por_mes(),
                margin_top="1em",
                value="stats",
            ),
            rx.tabs.content(
                #stats_ui(),
                #reportes_ui(),
                #rx.text("PAGOS"),
                mostrar_todos_los_pagos_por_tipo(),
                margin_top="1em",
                value="pagos",
            ),
            default_value="table",
            width="100%",
        ),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em", "5em"],
        #padding_y=["1.25em", "1.25em", "2em"],
        padding_y=["1.25em", "1.25em", "1em"],
    )


def _tabs_trigger_reporte(text: str, icon: str, value: str):
    return rx.tabs.trigger(
        rx.hstack(
            #rx.icon(icon, size=10),
            rx.heading(text, size="3"),
            spacing="2",
            align="center",
            width="100%",
        ),
        value=value,
    )

def seleccionar_usuarios()->rx.Component:
    return rx.select(
        ["Estudiantes", "Docentes", "Administradores", "Todos"],
        color="pink",
        variant="soft",
        radius="full",
        #width="100%",
        default_value="Estudiantes",
    )