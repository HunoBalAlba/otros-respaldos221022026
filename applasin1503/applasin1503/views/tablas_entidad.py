import reflex as rx
from ..backend.backend import State
from ..components.stats_selector_inscripcion import stats_selector
#from ..views.table import main_table
from ..views.tabla_usuarios import main_table_usuarios
from ..backend.form_create_user_state import FormCreateUserState
from ..backend.tabla_cursos_state import TableCursosState



from ..views.card_agregar_usuario import detalle_reguistro_usuario


#from ..views.tabla_horario_uno import agregar_cursos_a_horario,BasicChipsState

from .tabla_horario import DataEditorState_HP
from reflex.components.datadisplay.dataeditor import (
    DataEditorTheme,
)

#from ..views.table_horario_panel import main_table_panel
from ..views.table_horario_editar import main_table_panel,main_table_horario,card_uno_horario,mostrar_horas_seleccionados,card_dos_horario
#from ..views.panel_administrador import panel_administrador

#from ..views.table_horario_editar import main_table_panel
from ..views.tabla_cursos import main_table_cursos_finalizados
from ..views.tabla_estudiantes_inscritos import main_table_usuarios_estudiantes

from ..views.tabla_usuarios_e import main_table_usuarios_e

from ..backend.tabla_usuario_state import TableUsuarioState
from ..views.table_horario_editar import BasicChipsState
                    
#from ..views.tabla_todo_los_estudiantes_inscritos import TableTodoEstudianteInscritoState

dark_theme_snake_case = {
    "accent_color": "#8c96ff",
    "accent_light": "rgba(202, 206, 255, 0.253)",
    "text_dark": "#ffffff",
    "text_medium": "#b8b8b8",
    "text_light": "#a0a0a0",
    "text_bubble": "#ffffff",
    "bg_icon_header": "#b8b8b8",
    "fg_icon_header": "#000000",
    "text_header": "#a1a1a1",
    "text_header_selected": "#000000",
    "bg_cell": "#16161b",
    "bg_cell_medium": "#202027",
    "bg_header": "#212121",
    "bg_header_has_focus": "#474747",
    "bg_header_hovered": "#404040",
    "bg_bubble": "#212121",
    "bg_bubble_selected": "#000000",
    "bg_search_result": "#423c24",
    "border_color": "rgba(225,225,225,0.2)",
    "drilldown_border": "rgba(225,225,225,0.4)",
    "link_color": "#4F5DFF",
    "header_font_style": "bold 14px",
    "base_font_style": "13px",
    "font_family": "Inter, Roboto, -apple-system, BlinkMacSystemFont, avenir next, avenir, segoe ui, helvetica neue, helvetica, Ubuntu, noto, arial, sans-serif",
}
class TablasState(rx.State):
    stats_view: str = "age_salary"
    radar_toggle: bool = False
    area_toggle: bool = False

    def toggle_radarchart(self):
        self.radar_toggle = not self.radar_toggle

    def toggle_areachart(self):
        self.area_toggle = not self.area_toggle


def _age_salary_chart() -> rx.Component:
    return rx.cond(
        TablasState.area_toggle,
        rx.recharts.area_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.cartesian_grid(),
            rx.recharts.area(
                type_="monotone",
                data_key="average salary",
                stroke="#30A46C",
                fill="#5bb98bb3",
            ),
            rx.recharts.x_axis(data_key="age"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_age_salary_chart_data,
            min_height=325,
        ),
        rx.recharts.bar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(),
            rx.recharts.cartesian_grid(),
            rx.recharts.bar(
                data_key="average salary", stroke="#30A46C", fill="#5bb98bb3"
            ),
            rx.recharts.x_axis(data_key="age"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_age_salary_chart_data,
            min_height=325,
        ),
    )


def _position_salary_chart() -> rx.Component:
    return rx.cond(
        TablasState.radar_toggle,
        rx.recharts.radar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.radar(
                data_key="average salary",
                stroke="#0090FF",
                fill="#0091ffa1",
            ),
            rx.recharts.polar_grid(),
            rx.recharts.polar_angle_axis(data_key="position"),
            data=State.get_position_salary_chart_data,
            min_height=325,
        ),
        rx.recharts.bar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(),
            rx.recharts.cartesian_grid(),
            rx.recharts.bar(
                data_key="average salary", stroke="#0090FF", fill="#0091ffa1"
            ),
            rx.recharts.x_axis(data_key="position"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_position_salary_chart_data,
            min_height=325,
        ),
    )


def _team_salary_chart() -> rx.Component:
    return rx.cond(
        TablasState.area_toggle,
        rx.recharts.area_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.cartesian_grid(),
            rx.recharts.area(
                type_="monotone",
                data_key="average salary",
                stroke="#8E4EC6",
                fill="#8e4ec6a9",
            ),
            rx.recharts.brush(data_key="name", height=30, stroke="#8E4EC6"),
            rx.recharts.x_axis(data_key="team"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_team_salary_chart_data,
            min_height=325,
        ),
        rx.recharts.bar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.cartesian_grid(),
            rx.recharts.bar(
                data_key="average salary",
                stroke="#8E4EC6",
                fill="#8e4ec6a9",
            ),
            rx.recharts.brush(data_key="name", height=30, stroke="#8E4EC6"),
            rx.recharts.x_axis(data_key="team"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_team_salary_chart_data,
            min_height=325,
        ),
    )


def _college_salary_chart() -> rx.Component:
    return rx.cond(
        TablasState.area_toggle,
        rx.recharts.area_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.cartesian_grid(),
            rx.recharts.area(
                type_="monotone",
                data_key="average salary",
                stroke="#fdc313",
                fill="#ffc720a3",
            ),
            rx.recharts.brush(data_key="name", height=30, stroke="#fdc313"),
            rx.recharts.x_axis(data_key="college"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_college_salary_chart_data,
            min_height=325,
        ),
        rx.recharts.bar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(),
            rx.recharts.cartesian_grid(),
            rx.recharts.bar(
                data_key="average salary", stroke="#fdc313", fill="#ffc720a3"
            ),
            rx.recharts.brush(data_key="name", height=30, stroke="#fdc313"),
            rx.recharts.x_axis(data_key="college"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_college_salary_chart_data,
            min_height=325,
        ),
    )


def _age_team_chart() -> rx.Component:
    return rx.cond(
        TablasState.area_toggle,
        rx.recharts.area_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(cursor=False),
            rx.recharts.cartesian_grid(),
            rx.recharts.area(
                data_key="average age",
                type_="monotone",
                stroke="#FFA500",
                fill="#ffa6009e",
            ),
            rx.recharts.brush(data_key="team", height=30, stroke="#FFA500"),
            rx.recharts.x_axis(data_key="team"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_team_age_average_data,
            min_height=325,
        ),
        rx.recharts.bar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(),
            rx.recharts.cartesian_grid(),
            rx.recharts.bar(data_key="average age", stroke="#FFA500", fill="#ffa6009e"),
            rx.recharts.brush(data_key="team", height=30, stroke="#FFA500"),
            rx.recharts.x_axis(data_key="team"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_team_age_average_data,
            min_height=325,
        ),
    )


def _age_position_chart() -> rx.Component:
    return rx.cond(
        TablasState.radar_toggle,
        rx.recharts.radar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(),
            rx.recharts.radar(
                data_key="average age",
                stroke="#E54666",
                fill="#e54666a0",
            ),
            rx.recharts.polar_grid(),
            rx.recharts.polar_angle_axis(data_key="position"),
            data=State.get_position_age_average_data,
            min_height=325,
        ),
        rx.recharts.bar_chart(
            rx.recharts.legend(),
            rx.recharts.graphing_tooltip(),
            rx.recharts.cartesian_grid(),
            rx.recharts.bar(data_key="average age", stroke="#E54666", fill="#e54666a0"),
            rx.recharts.brush(data_key="position", height=30, stroke="#E54666"),
            rx.recharts.x_axis(data_key="position"),
            rx.recharts.y_axis(type_="number", scale="auto", hide=True),
            data=State.get_position_age_average_data,
            min_height=325,
        ),
    )


def _radar_toggle() -> rx.Component:
    return rx.cond(
        TablasState.radar_toggle,
        rx.icon_button(
            rx.icon("pentagon", size=24),
            size="3",
            cursor="pointer",
            variant="soft",
            on_click=TablasState.toggle_radarchart,
        ),
        rx.icon_button(
            rx.icon("bar-chart-3", size=24),
            size="3",
            cursor="pointer",
            variant="soft",
            on_click=TablasState.toggle_radarchart,
        ),
    )


def _area_toggle() -> rx.Component:
    return rx.cond(
        TablasState.area_toggle,
        rx.icon_button(
            rx.icon("area-chart", size=24),
            size="3",
            cursor="pointer",
            variant="soft",
            on_click=TablasState.toggle_areachart,
        ),
        rx.icon_button(
            rx.icon("bar-chart-3", size=24),
            size="3",
            cursor="pointer",
            variant="soft",
            on_click=TablasState.toggle_areachart,
        ),
    )

def _accordion_header_usuarios(icon: str, text: str, item: str) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.icon(icon, size=24),
            #rx.heading(text + f" ({(TableCursosState.players.length())})", size="5"),
            rx.heading(text , size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        rx.flex(
            rx.flex(rx.box(rx.badge("Estudiantes", color_scheme="crimson")),rx.box(rx.text(f"{TableUsuarioState.nro_estudiantes}")),justify="between",width="100%",spacing="2",),
            rx.flex(rx.box(rx.badge("Instructores", color_scheme="orange")),rx.box(rx.text(f"{TableUsuarioState.nro_docentes}")),justify="between",width="100%",spacing="2",),
            rx.flex(rx.box(rx.badge("Administradores", color_scheme="cyan")),rx.box(rx.text(f"{TableUsuarioState.nro_administradores}")),justify="between",width="100%",spacing="2",),
            
            spacing="1",
            width="100%",
            #spacing="2",
            justify="between",
            
            direction="column",
        ),
        

    )

def _accordion_header_cursos(icon: str, text: str, item: str) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.icon(icon, size=24),
            #rx.heading(text + f" ({(TableCursosState.players.length())})", size="5"),
            rx.heading(text , size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        rx.flex(
            rx.flex(rx.box(rx.badge("Abiertos", color_scheme="indigo")),rx.box(rx.text(f"{TableCursosState.nro_cursos_vigentes}")),justify="between",width="100%",spacing="2",),
            rx.flex(rx.box(rx.badge("Cerrados", color_scheme="orange")),rx.box(rx.text(f"{TableCursosState.nro_cursos_cerrados}")),justify="between",width="100%",spacing="2",),
            
            spacing="1",
            width="100%",
            #spacing="2",
            justify="between",
            
            direction="column",
        ),
        

    )


def _accordion_header_horario(icon: str, text: str, item: str) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.icon(icon, size=24),
            #rx.heading(text + f" ({(TableCursosState.players.length())})", size="5"),
            rx.heading(text , size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        rx.flex(
            rx.flex(rx.box(rx.badge("Nro. Laboratorios Disponible", color_scheme="indigo")),rx.box(rx.text(f"{BasicChipsState.nro_laboratorios_disponibles}")),justify="between",width="100%",spacing="2",),
            rx.flex(rx.box(rx.badge("Nro. Paralelo sin horario", color_scheme="orange")),rx.box(rx.text(f"{BasicChipsState.nro_paralelos_sin_horario}")),justify="between",width="100%",spacing="2",),
            rx.flex(rx.box(rx.badge("Nro. Paralelo con horario", color_scheme="teal")),rx.box(rx.text(f"{BasicChipsState.nro_paralelos_con_horario}")),justify="between",width="100%",spacing="2",),
            
            spacing="1",
            width="100%",
            #spacing="2",
            justify="between",
            
            direction="column",
        ),
        

    )

def accordion_usuarios()->rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=_accordion_header_usuarios("shield-half", "Usuarios", "teams"),
            content=rx.vstack(
                #graduation-cap
                contenedor_de_usuarios(),
                #main_table_usuarios(),
                 #main_table(),
            ),
            value="teams",
        ),
        collapsible=True,
        #default_value="teams",
        type="single",
        #variant="ghost",
        variant="outline",
        width="100%",

    )


# def accordion_usuarios_estudiantes()->rx.Component:
#     return rx.accordion.root(
#         rx.accordion.item(
#             header=_accordion_header_usuarios("shield-half", "Estudiantes", "teams"),
#             content=rx.vstack(
#                 main_table_todo_los_estudiantes(),
#                 #graduation-cap
#                 #contenedor_de_usuarios(),
#                 #main_table_usuarios(),
#                  #main_table(),
#             ),
#             value="teams",
#         ),
#         collapsible=True,
#         #default_value="teams",
#         type="single",
#         #variant="ghost",
#         variant="outline",
#         width="100%",

#     )

def tablas_ui_entidades() -> rx.Component:
    return rx.flex(
        rx.scroll_area(
            #accordion_cursos(),
            stats_selector(),
            scrollbars="vertical",
            width=["100%", "100%", "100%", "65%"],
            height=["100%", "100%", "100%", "calc(100vh - 300px)"],
            type="always",
        ),
        rx.vstack(
            rx.cond(
                True,
                rx.fragment(
                    rx.cond(
                        FormCreateUserState.detalles_habilitado,
                        rx.fragment(),
                        rx.fragment(
                            detalle_reguistro_usuario(),
                        ),
                        
                        
                    ),
                ),
                rx.fragment(),
            ),
            #main_table(),
            #panel_administrador(),
        # rx.callout(
        #     "Estudiantes",
        #     icon="graduation-cap",
        #     variant="outline",
        # ),
        #accordion_horario(),
        #accordion_usuarios_estudiantes(),
        accordion_usuarios(),
        accordion_cursos(),
        
            # rx.match(
            #     TablasState.stats_view,
            #     ("age_salary", _age_salary_chart()),
            #     ("age_team", _age_team_chart()),
            #     ("age_position", _age_position_chart()),
            #     ("position_salary", _position_salary_chart()),
            #     ("team_salary", _team_salary_chart()),
            #     ("college_salary", _college_salary_chart()),
            # ),
            width="100%",
            justify="center",
            #padding_x=["0em", "0em", "0em", "0em", "6em"],
            padding_x=["0em", "0em", "0em", "0em", "0em"],
            #as_child=True,
        ),
        flex_direction=["column-reverse", "column-reverse", "column-reverse", "row"],
        #spacing="9",
        spacing="3",
        width="100%",
    )
#############################
def contenedor_de_usuarios()->rx.Component:
    return rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger_usuario("Estudiantes", "home", value="panel",tipo_uu="Estudiante"),
                #_tabs_trigger_usuario("Docentes", "notebook-pen", value="registrar",tipo_uu="Docente"),
                #_tabs_trigger_usuario("Administradores", "bar-chart-3", value="stats",tipo_uu="Administrador"),
            ),
            rx.tabs.content(
                rx.text("Estudiantes"),
                main_table_usuarios_e(),
                #Contenedor_panel_cursos(),
                #main_table(),
                margin_top="1em",
                value="panel",
            ),
            # rx.tabs.content(
            #     #tablas_ui_entidades(),
            #     rx.text("docentes"),
            #     main_table_usuarios(),
            #     margin_top="1em",
            #     value="registrar",
            # ),
            # rx.tabs.content(
            #      #es_borrado
            #      #fecha_borrado
            #     rx.text("Administradores"),
            #     main_table_usuarios(),
            #     #stats_ui(),
            #     margin_top="1em",
            #     value="stats",
            # ),
            default_value="panel",
            width="100%",
        ),


def _tabs_trigger(text: str, icon: str, value: str):
    return rx.tabs.trigger(
        #rx.vstack(
        rx.hstack(
            rx.icon(icon, size=18),
            #rx.icon(icon, size=24),
            rx.heading(text, size="2"),
            #rx.heading(text, size="5"),
            spacing="1",
            align="center",
            width="100%",
        ),
        value=value,
        
    )
def _tabs_trigger_cursos(text: str, icon: str, value: str,estado:str):
    return rx.tabs.trigger(
        #rx.vstack(
        rx.hstack(
            rx.icon(icon, size=18),
            #rx.icon(icon, size=24),
            rx.heading(text, size="2"),
            #rx.heading(text, size="5"),
            spacing="1",
            align="center",
            width="100%",
        ),
        value=value,
        #on_click=TableCursosState.load_entries_cursos_por_estado(estado),
    )

def _tabs_trigger_usuario(text: str, icon: str, value: str,tipo_uu:str):
    return rx.tabs.trigger(
        #rx.vstack(
        rx.hstack(
            rx.icon(icon, size=18),
            #rx.icon(icon, size=24),
            rx.heading(text, size="2"),
            #rx.heading(text, size="5"),
            spacing="1",
            align="center",
            width="100%",
        ),
        value=value,
        on_click=TableUsuarioState.load_entries_usuarios(tipo_uu)
    )
    
    

def accordion_cursos()->rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=_accordion_header_cursos("shield-half", "Cursos", "teams"),
            content=rx.vstack(
                tabs_de_cursos(),
            ),
            value="teams",
        ),
        collapsible=True,
        #default_value="teams",
        type="single",
        variant="outline",
        #variant="ghost",
        
        width="100%",

        #collapsible=True,
        #width="100%",
        #variant="ghost",
        #width="300px",
        #orientation="vertical",
    )
def contenedor_de_horario_y_edicion()->rx.Component:
    return rx.vstack(
        rx.tabs.root(
            rx.tabs.list(
                rx.tabs.trigger("Horario", value="hora"),
                rx.tabs.trigger("Asignar Horario", value="hora_e"),
                #rx.tabs.trigger("Editar Horario", value="hora_e",on_click=BasicChipsState.preparar_para_asignar_horario_a_los_cursos_vigentes,),
                # _tabs_trigger("Horario", "home", value="hora"),
                # _tabs_trigger("Editar Horario", "notebook-pen", value="hora_e"),
            ),
                rx.tabs.content(
                    #Contenedor_panel_cursos(),
                    #panel_administrador(),
                    #main_table(),
                    main_table_panel(),
                    margin_top="1em",
                    value="hora",
                ),
                rx.tabs.content(
                    
                    rx.flex(
                        card_uno_horario(),
                        mostrar_horas_seleccionados(),   
                        spacing="2",
                        direction="column",
                        #width="100%",
                    ),
                    rx.box(
                            main_table_horario(),
                    ),        
                    rx.flex(
                        card_dos_horario(),
                        
                        # spacing="2",
                        # direction="column",
                        spacing="2",
                        direction="column",
                        #width="100%",
                    ),
                    margin_top="1em",
                    value="hora_e",
                    #on_click=BasicChipsState.preparar_para_asignar_horario_a_los_cursos_vigentes(),
                ),
            
            default_value="hora",
            width="100%",
            ),
        
        width="100%",
        spacing="1",
        # padding_x=["1.5em", "1.5em", "3em", "5em"],
        # padding_y=["1.25em", "1.25em", "2em"],
    )

def accordion_horario()->rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=_accordion_header_horario("shield-half", "Horario", "teams"),
            # header=rx.vstack(
            #     rx.text("horario")),
                
            content=rx.vstack(
                contenedor_de_horario_y_edicion(),
                # rx.data_editor(
                #     columns=DataEditorState_HP.cols,
                #     data=DataEditorState_HP.data,
                #     #row_height=80,
                #     smooth_scroll_x=True,
                #     smooth_scroll_y=True,
                #     column_select="single",
                #     theme=DataEditorTheme(**dark_theme_snake_case),
                #     height="30vh",
                #     on_cell_clicked=DataEditorState_HP.click_cell,
                #     prevent_diagonal_scrolling=True,
                # ),
                #horario_cursos_aulas(),
                #rx.text("horario")
                #agregar_cursos_a_horario(),
            ),
            value="teams",
            
            #on_click=BasicChipsState.cambiar_modo_lectura(True)
            #on_click=BasicChipsState.preparar_para_asignar_horario_a_los_cursos_vigentes()
        ),
        collapsible=True,
        default_value="teams",
        type="single",
        variant="outline",
        #variant="ghost",
        
        width="100%",
        

        #collapsible=True,
        #width="100%",
        #variant="ghost",
        #width="300px",
        #orientation="vertical",
    )

def tabs_de_cursos()->rx.Component:
     return rx.tabs.root(
            rx.tabs.list(
                #_tabs_trigger_cursos("Cursos Vigentes", "home", value="aa",estado="En Curso"),
                _tabs_trigger_cursos("Cursos Cerrados", "notebook-pen", value="bb",estado="Finalizado"),

            ),
            # rx.tabs.content(
            #     rx.text("Cursos Vigentes"),
            #     main_table_usuarios_estudiantes(id_curso=id_curso,detalle_c=detalle_c),
            #     margin_top="1em",
            #     value="aa",
            # ),
            rx.tabs.content(
                 rx.text("Cursos Cerrados"),
                 main_table_cursos_finalizados(),
                #main_table(),
                #tablas_ui_entidades(),
                #accordion_cursos_finalizados(),
                margin_top="1em",
                value="bb",
            ),
            
            default_value="bb",
            width="100%",
        ),


# ######################
# def horario_cursos_aulas()->rx.Component:
#     lista_horas:list[str]=["08 - 09","08 - 09","08 - 09","08 - 09","08 - 09"]
#     return rx.vstack(
#         horario_tres(),
#         tabla_horario_dos(),
#         #rx.text(f" cliked cell {DataEditorState_HP.clicked_data}"),
#         # rx.grid(
            
            
#         #         rx.card("Hora"),
#         #         rx.card("Lunes"),
#         #         rx.card("Martes"),
#         #         rx.card("Miercoles"),
#         #         rx.card("Jueves"),
#         #         rx.card("Viernes"),
#         #         rx.card("Sábado"),
                
            
#         #     rx.card("08 - 09", height="10vh"),
#         #                 rx.foreach(
#         #         rx.Var.range(6),
#         #         lambda i : rx.card(f"Card {i + 1}", height="10vh"),
#         #     ),
#         #     columns="7",
#         #     spacing="4",
#         #     width="100%",
#         # ),
#         # rx.grid(
#         #     rx.foreach(
#         #         lista_horas,
#         #         lambda i: rx.card(f"Card {i }", height="10vh"),
#         #     ),
#         #     rows="4",
#         #     flow="column",
#         #     justify="between",
#         #     spacing="4",
#         #     width="100%",
#         # ),
#         #rx.text(f" cliked cell {DataEditorState_HP.click_cell}"),
#         #rx.text(f" cliked cell {DataEditorState_HP.clicked_data}"),
#         #rx.text(f" cliked cell {DataEditorState_HP.get_clicked_data}"),
#         # rx.data_editor(
#         #     columns=DataEditorState_HP.cols,
#         #     data=DataEditorState_HP.data,
#         #     on_cell_clicked=DataEditorState_HP.click_cell,
#         # ),
#         #rx.scroll_area(
            
#             # type="always",
#             # scrollbars="both",
#             # style={"height": 280},
#             # ),

#     )