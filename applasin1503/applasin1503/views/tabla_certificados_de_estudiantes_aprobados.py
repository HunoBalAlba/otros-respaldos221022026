import reflex as rx
from ..backend.tabla_usuario_state import TableUsuarioState
from ..model.p_u_model import PersonaUsuario
from ..backend.data_items import teams_dict, position_dict,tipo_usuario_dict
#from ..components.item_badges import item_badge
from ..components.item_badges import item_badge
from ..backend.form_edit_user_state import FormEditUserState
from ..backend.login_state import LoginState
from ..views.card_edit_user import editar_usuario_form
from ..views.tabla_certificados_estudiante import main_table_certificados_estudiante
from ..model.detalle_estudiante_inscrito_model import DetalleEstudianteInscrito
from ..backend.tabla_estudiantes_inscritos_a_un_curso_state import TableEstudianteInscritoState

from ..model.detalle_curso_model import DetalleCurso

from ..backend.panel_administrador_state import PanelAdministradorState

def _header_cell(text: str, icon: str) -> rx.Component:
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            spacing="2",
        ),
    )

def _show_player(player: DetalleEstudianteInscrito, index: int) -> rx.Component:
    bg_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 1),
        rx.color("accent", 2),
    )
    hover_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 3),
        rx.color("accent", 3),
    )
    return rx.table.row(
        rx.table.row_header_cell(
            rx.vstack(
                rx.text(player.paterno),
                rx.text(player.materno),
            ),
            
            ),
        # rx.table.cell(item_badge(player.team, teams_dict)),
        rx.table.cell(player.nombre),
        rx.table.cell(player.ci),
        # rx.table.cell(item_badge(player.position, position_dict)),
        rx.table.cell(rx.button("...")),
        # rx.table.cell(player.height),
        # rx.table.cell(player.weight),
        # rx.table.cell(player.college),
        # rx.table.cell(player.salary),
        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )


def _pagination_view() -> rx.Component:
    return (
        rx.hstack(
            rx.text(
                "Page ",
                rx.code(TableEstudianteInscritoState.page_number),
                f" of {TableEstudianteInscritoState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=TableEstudianteInscritoState.first_page,
                    opacity=rx.cond(TableEstudianteInscritoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableEstudianteInscritoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=TableEstudianteInscritoState.prev_page,
                    opacity=rx.cond(TableEstudianteInscritoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableEstudianteInscritoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=TableEstudianteInscritoState.next_page,
                    opacity=rx.cond(TableEstudianteInscritoState.page_number == TableEstudianteInscritoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableEstudianteInscritoState.page_number == TableEstudianteInscritoState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=TableEstudianteInscritoState.last_page,
                    opacity=rx.cond(TableEstudianteInscritoState.page_number == TableEstudianteInscritoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableEstudianteInscritoState.page_number == TableEstudianteInscritoState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                align="center",
                spacing="2",
                justify="end",
            ),
            spacing="5",
            margin_top="1em",
            align="center",
            width="100%",
            justify="end",
        ),
    )


def card_detalle_curso_sobre_tabla(
        id_curso:str,
        icon:str,
        icon_color:str,
        detalle_c:DetalleCurso=DetalleCurso()
    )->rx.Component:
    return rx.card(
        rx.flex(
            rx.flex(
                #rx.image(src="/logo_i.png", width="80px", height="80px"),
                rx.image(src=rx.get_upload_url(f"{detalle_c.nombre_logo}"), width="100px", height="auto"),
                rx.flex(
                    rx.hstack(
                        rx.heading(
                            f"{detalle_c.titulo}",
                            size="6",
                            mb="1",
                        ),
                        rx.text(
                            f"{detalle_c.nivel}",
                            size="6",
                            mb="1",
                        )
                    ),

                    rx.text(
                            f"Inicio: {detalle_c.fecha_inicio}",
                            size="1",
                            color=rx.color("gray", 10),
                        ),
                    rx.text(
                            f"Duradcion: {detalle_c.duracion}",
                            size="1",
                            color=rx.color("gray", 10),
                        ),
                    rx.text(
                            #"ghgh",
                            f"Horario: {detalle_c.horario}",
                            size="1",
                            color=rx.color("gray", 10),
                        ),
                        spacing="1",
                        direction="column",
                ),
                spacing='4',
                direction="row",
            ),
            rx.divider(width="100%"),
            #rx.divider(width="300px"),
            rx.flex(
                rx.flex(
                    rx.badge(
                        rx.icon(tag="User", size=34),
                        color_scheme=icon_color,
                        radius="full",
                        padding="0.7rem",
                    ),
                    rx.flex(
                        rx.heading(
                            #"fff",
                            f"{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}/20",
                            size="6",
                            weight="bold",
                        ),
                        rx.text("Inscritos", size="4", weight="medium"),
                        spacing="1",
                        height="100%",
                        align_items="start",
                        width="100%",

                        direction="column",
                    ),
                    spacing='3',
                    direction="row",
                ),

                    rx.flex(
                        rx.heading(
                            #"sss",
                            f"{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}",
                            size="3",
                            weight="bold",
                        ),
                        rx.text("Deben", size="4", weight="medium"),
                        spacing="1",
                        #height="100%",
                        align_items="center",
                        #width="100%",
                        direction="column",
                    ),
                    # rx.flex(
                    #     #rx.icon(tag="chevron_right",on_click=rx.redirect("https://reflex.dev/")),
                    #     rx.badge(
                    #         mostrar_lista_estudiante_en_el_curso_dialogo_component(id_curso),
                    #     ),
                    #     align_items="center",
                    # ),


                #height="100%",
                #spacing="4",
                #align="center",
                #width="100%",
                #direction="row",

                justify="between",
            ),
            rx.divider(width="100%"),
            rx.hstack(
                rx.text(
                    "Instructor: ",
                    size="2",
                    color=rx.color("gray", 10),
                ),
                rx.heading(

                            f"Lic. {detalle_c.nombre_i} {detalle_c.paterno} {detalle_c.materno} - Paralelo: {detalle_c.paralelo}",
                            size="1",
                            weight="bold",
                        ),
                align="center",
                width="100%",
            ),

            rx.flex(
                        rx.flex(
                            rx.heading(
                                f"0",
                                size="3",
                                weight="bold",
                            ),
                            rx.text("Aprobados", size="4", weight="medium"),
                            spacing="1",
                            #height="100%",
                            #align_items="start",
                            #align_items="center",
                            #width="100%",

                            #direction="row",
                            align_items="center",
                            #spacing="1",

                            direction="column",
                            #spacing="1",
                        ),
                        rx.flex(
                            rx.heading(
                                #"ffff",
                                f"{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}",
                                size="3",
                                weight="bold",
                            ),
                            rx.text("Reprobados", size="4", weight="medium"),
                            spacing="1",
                            height="100%",
                            #align_items="start",
                            #align_items="center",
                            #width="100%",

                            #direction="row",
                            #align_items="end",
                            #spacing="1",
                            align_items="center",
                            direction="column",
                            #spacing="1",
                        ),
                        #width="100%",
                        #justify="between",
                        justify="between",
                        #direction="row",
            ),



            # rx.cond(
            #     True,
            #     rx.hstack(
            #         #card_seleccion_de_estudiante(),
            #         #mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id=player.id),
            #         mostrar_lista_estudiante_en_el_curso_dialogo_component(),
            #         as_child=True,
            #     ),
            #     rx.hstack(
            #         acordion_lista_estudiantes(),

            #         as_child=True,
            #     ),
            # ),
            width="100%",
            spacing="1",
            direction="column",
        ),
        #size="1",
        size="3",
        width="100%",
        #box_shadow=styles.box_shadow_style,
    ),


def main_table_usuarios_estudiantes(
        id_curso:str,
        icon:str,
        icon_color:str,
        detalle_c:DetalleCurso=DetalleCurso()
        ) -> rx.Component:
    
    return rx.fragment(
         rx.flex(
            #rx.divider(),
            card_detalle_curso_sobre_tabla(id_curso=id_curso,icon=icon,icon_color=icon_color,detalle_c=detalle_c),
            #rx.divider(),

                ),
      rx.flex(
            rx.cond(
                TableEstudianteInscritoState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableEstudianteInscritoState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableEstudianteInscritoState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "nombre",
                    "paterno",
                    "materno",
                    "ci",
                    
                ],
                placeholder="Sort By: paterno",
                size="3",
                on_change=TableEstudianteInscritoState.set_sort_value,
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=TableEstudianteInscritoState.setvar("search_value", ""),
                    display=rx.cond(TableEstudianteInscritoState.search_value, "flex", "none"),
                ),
                value=TableEstudianteInscritoState.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=TableEstudianteInscritoState.set_search_value,
            ),
            align="center",
            justify="end",
            spacing="3",
            wrap="wrap",
            width="100%",
            padding_bottom="1em",
        ),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    _header_cell("Apellidos", "square-user-round"),
                    _header_cell("Nombres", "shield-half"),
                    _header_cell("ci", "hash"),
                    # _header_cell("Position", "person-standing"),
                    # _header_cell("Age", "user"),
                    # _header_cell("Height", "ruler"),
                    # _header_cell("Weight", "weight"),
                     _header_cell("Opciones", "graduation-cap"),
                    # _header_cell("Salary", "dollar-sign"),
                ),
            ),
            rx.table.body(
                rx.foreach(
                    TableEstudianteInscritoState.get_current_page,
                    lambda player, index: _show_player(player, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        _pagination_view(),
    )