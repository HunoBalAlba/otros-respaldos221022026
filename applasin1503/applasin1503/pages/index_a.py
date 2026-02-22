"""The settings page."""

from ..templates import template

import reflex as rx
# from ..views.color_picker import primary_color_picker, secondary_color_picker
# from ..views.radius_picker import radius_picker
# from ..views.scaling_picker import scaling_picker

from ..views.navbar_user import navbar_lasin

from ..views.tablas_entidad import tablas_ui_entidades

from ..views.tablas_entidad import accordion_horario

from ..backend.login_state import LoginState
from ..views.stats_cards import stats_card_admin
from ..backend.panel_administrador_state import PanelAdministradorState

from ..views.table_horario_editar import BasicChipsState
from ..backend.inscripcion_cursos_state import IncripcionCursosState
from ..backend.habilitar_cursos_state import HabilitarCursoState
from ..backend.tabla_usuario_state import TableUsuarioState
from ..backend.tabla_cursos_state import TableCursosState
from ..backend.form_create_user_state  import FormCreateUserState


from ..backend.tabla_usuario_e_state import TableUsuarioEstudianteState
from ..components.tab_trigger import _tabs_trigger
from .settings import settings
    
def cards_para_administradores_()->rx.Component:
    return rx.grid(
        rx.cond(
            PanelAdministradorState.carga_pendiente,
            rx.fragment(),
            rx.fragment(
                rx.foreach(
                    PanelAdministradorState.dic_cursos_con_estudiante.keys(),
                    #lambda llaves:card_cursos_publicas(),
                    # lambda llaves:stats_card_admin(
                    lambda llaves:stats_card_admin(
                        id_curso=llaves,
                        stat_name=f"{llaves}",
                        value=12,
                        prev_value=25,
                        icon="users",
                        icon_color="blue",
                        detalle_c=PanelAdministradorState.dic_detalle_curso[llaves]
                    ),
                ),
            ),
        ),
         
        gap="1rem",
        grid_template_columns=[
            "1fr",
            "repeat(1, 1fr)",
            #"repeat(1, 1fr)",
            "repeat(2, 1fr)",
            #"repeat(2, 1fr)",
            #"repeat(3, 1fr)",
            #"repeat(3, 1fr)",
            #"repeat(4, 1fr)",
        ],
        #flex_wrap="wrap",
        width="100%",
    )
    
def panel_administrador_a()->rx.Component:
    return rx.vstack(
        
        rx.flex(
            rx.box(cards_para_administradores_(), width=["100%", "100%", "100%", "60%"]),
            email_gen_ui(),
            spacing="6",
            width="100%",
            flex_direction=["column", "column", "column", "row"],
        ),
        # height="100vh",
        # bg=rx.color("accent", 1),
         width="100%",
        # spacing="6",
        # padding_x=["1.5em", "1.5em", "3em"],
        # padding_y=["1em", "1em", "2em"],
    )

@template(route="/index_a", title="Administrador"
          ,on_load=[PanelAdministradorState.cargar_dic_estudiantes_por_cursos_actuales
             ,BasicChipsState.preparar_para_asignar_horario_a_los_cursos_vigentes
             ,IncripcionCursosState.cargar_estudiantes_a_la_lista_22
             ,HabilitarCursoState.preparar_habilitar_cursos
             #,TableUsuarioState.load_entries_usuarios("Estudiante")
             ,TableUsuarioEstudianteState.load_entries_usuarios_estudiantes
             ,TableCursosState.load_entries_cursos_por_estado("En Curso")
             ,TableCursosState.load_entries_cursos_por_estado("Finalizado")
             ,FormCreateUserState.reset_de_atributos
             #,TableUsuarioEstudianteState.load_entries_usuarios_ee("Estudiante")
             ],)
def index_a() -> rx.Component:
    """The settings page.

    Returns:
        The UI for the settings page.
    """
    return rx.vstack(
        navbar_lasin(),
        rx.cond(
            LoginState.tipo_usuario=='a',
            rx.fragment(
                #pagina_admin(),
                rx.tabs.root(
                    rx.tabs.list(
                        _tabs_trigger("Panel", "home", value="panel"),
                        _tabs_trigger("Registrar", "notebook-pen", value="registrar"),
                        _tabs_trigger("Horario", "calendar-range", value="horario"),
                        _tabs_trigger("Apariencia", "wrench", value="apa"),
                        #_tabs_trigger("Estadisticas", "bar-chart-3", value="stats"),
                    ),
                    rx.tabs.content(
                        #Contenedor_panel_cursos(),
                        panel_administrador_a(),
                        #main_table(),
                        margin_top="1em",
                        value="panel",
                    ),
                    rx.tabs.content(
                        tablas_ui_entidades(),
                        margin_top="1em",
                        value="registrar",
                    ),
                    rx.tabs.content(
                        accordion_horario(),
                        margin_top="1em",
                        value="horario",
                    ),
                    rx.tabs.content(
                        settings(),
                        margin_top="1em",
                        value="apa",
                    ),
                    # rx.tabs.content(
                    #      #es_borrado
                    #      #fecha_borrado
                        
                    #     stats_ui(),
                    #     margin_top="1em",
                    #     value="stats",
                    # ),
                    default_value="panel",
                    width="100%",
                ),
            ),
            rx.fragment(
                rx.center(
                    rx.image(src="/nerd-radar-nerd.gif", height="100%"),
                    #background_color="var(--plum-3)",
                    background_color="black",
                    border_radius="10px",
                    width="100%",
                    margin="16px",
                    padding="16px",
                    on_click=rx.redirect("/")
                ),
                
            ),
        ),

        spacing="7",
        width="100%",
    )

def options():
    return rx.vstack(
        rx.vstack(
            rx.heading("Length limit: n", size="5"),
            rx.slider(
                min=500,
                max=1500,
                default_value=1000,
                step=25,
                size="2",
                #on_change=State.set_length,
            ),
            width="100%",
        ),
        rx.vstack(
            rx.heading("Choose a tone", size="5"),
            rx.select(
                items=[
                    "😊 Formal",
                    "😎 Casual",
                    "😀 Friendly",
                    "🧐 Convincing",
                    "🙏 Humble",
                    "😰 Urgent",
                    "😂 Humorous",
                ],
                default_value="😊 Formal",
                size="3",
                #on_change=State.set_tone,
            ),
            width="100%",
        ),
        spacing="5",
        width="100%",
    )

def email_box():
    return rx.box(
        rx.scroll_area(
            rx.icon_button(
                rx.icon("copy"),
                variant="soft",
                color_scheme="gray",
                size="2",
                on_click=[
                    rx.set_clipboard("Click 'Generate Email' to generate a personalized sales email."),
                    rx.toast.info("Copied to clipboard"),
                ],
                cursor="pointer",
                position="absolute",
                bottom="1px",
                right="1px",
                z_index="10",
            ),
            #rx.text(State.email_content_data, line_height="1.75"),
            type="auto",
            scrollbars="vertical",
            height="100%",
            position="relative",
        ),
        width="100%",
        height=["200px", "200px", "250px"],
    )

def email_gen_ui():
    return (
        rx.card(
            rx.flex(
                email_box(),
                rx.divider(),
                options(),
                flex_direction=[
                    "column-reverse",
                    "column-reverse",
                    "column-reverse",
                    "column",
                ],
                padding=["0.5em", "0.5em", "1em"],
                spacing="5",
            ),
            width=["100%", "100%", "100%", "40%"],
        ),
    )
