import reflex as rx
from ..backend.tabla_usuario_state import TableUsuarioState
from ..model.p_u_model import PersonaUsuario
from ..backend.data_items import teams_dict, position_dict,tipo_usuario_dict
#from ..components.item_badges import item_badge
from ..components.item_badges import item_badge
from ..backend.form_edit_user_state import FormEditUserState
from ..backend.login_state import LoginState
from .card_edit_user import editar_usuario_form
#from .tabla_certificados_estudiante import main_table_certificados_estudiante
from ..model.detalle_estudiante_inscrito_model import DetalleEstudianteInscrito
from ..backend.tabla_estudiantes_inscritos_curso_finnalizsdo_state import TableEstudianteInscritoCursoFinalizadoState

from ..model.detalle_curso_model import DetalleCurso

from ..backend.panel_administrador_state import PanelAdministradorState
from .card_evaluar_estudiante import form_evaluacion

from ..backend.tabla_certificados_estudiante_state import TableCertificadosEstudianteState

from ..views.card_evaluar_estudiante import FormNotaState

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
        #rx.table.cell(player.ci),
        #arrow_color = "grass" if value > prev_value else "tomato"  background_color="yellow",
        rx.cond(
            player.nota>50,
            rx.fragment(rx.table.cell(rx.badge(player.nota,color_scheme="grass",),),),
            rx.fragment(rx.table.cell(rx.badge(player.nota,color_scheme="ruby",)),),

        ),
        
        rx.cond(
            player.nota>50,
            rx.fragment(rx.table.cell(opciones_de_acciones_de_estudiante(id_historial=player.historial_id,id_estudiante_inscrito=player.id,nombre_completo_e=f"{player.paterno} {player.materno} {player.nombre}")),),
            rx.fragment(rx.table.cell(""))
        ),
        # rx.table.cell(player.height),
        # rx.table.cell(player.weight),
        # rx.table.cell(player.college),
        # rx.table.cell(player.salary),
        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )

def opciones_de_acciones_de_estudiante(
        id_historial:int,
        id_estudiante_inscrito:int,
        nombre_completo_e:str
        
)-> rx.Component:
    return rx.flex(
                    rx.flex(                        
                        #rx.icon(tag="chevron_right",on_click=rx.redirect("https://reflex.dev/")),
                        rx.button(
                            #rx.text("Reservar Cupo", size="4"),
                            rx.icon("file-down", size=26),
                            #width="100%",
                            #size=28,
                            stroke_width=1.5,
                            cursor="pointer",
                            flex_shrink="0",
                        
                        ),
                        
                        #rx.badge(

                            


                            #mostrar_lista_certificados_de_estudiante_dialogo_component(id_estudiante_inscrito=id_estudiante_inscrito),
                        
                        
                        
                        
                        #),
                        align_items="center",
                    ),
                    # rx.flex(                        
                    #     #rx.icon(tag="chevron_right",on_click=rx.redirect("https://reflex.dev/")),
                    #     rx.badge(
                    #         evaluar_estudiante_dialogo_component(id_historial=id_historial,nombre_completo_e=nombre_completo_e),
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
def _pagination_view() -> rx.Component:
    return (
        rx.hstack(
            rx.text(
                "Page ",
                rx.code(TableEstudianteInscritoCursoFinalizadoState.page_number),
                f" of {TableEstudianteInscritoCursoFinalizadoState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=TableEstudianteInscritoCursoFinalizadoState.first_page,
                    opacity=rx.cond(TableEstudianteInscritoCursoFinalizadoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableEstudianteInscritoCursoFinalizadoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=TableEstudianteInscritoCursoFinalizadoState.prev_page,
                    opacity=rx.cond(TableEstudianteInscritoCursoFinalizadoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableEstudianteInscritoCursoFinalizadoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=TableEstudianteInscritoCursoFinalizadoState.next_page,
                    opacity=rx.cond(TableEstudianteInscritoCursoFinalizadoState.page_number == TableEstudianteInscritoCursoFinalizadoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableEstudianteInscritoCursoFinalizadoState.page_number == TableEstudianteInscritoCursoFinalizadoState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=TableEstudianteInscritoCursoFinalizadoState.last_page,
                    opacity=rx.cond(TableEstudianteInscritoCursoFinalizadoState.page_number == TableEstudianteInscritoCursoFinalizadoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableEstudianteInscritoCursoFinalizadoState.page_number == TableEstudianteInscritoCursoFinalizadoState.total_pages, "gray", "accent"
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
                        color_scheme="lime",
                        radius="full",
                        padding="0.7rem",
                    ),
                    rx.flex(
                        rx.heading(
                            #"fff",
                            f"{TableEstudianteInscritoCursoFinalizadoState.players.length()}/{detalle_c.cupo}",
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
                            f"{TableEstudianteInscritoCursoFinalizadoState.players.length()}",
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
                                f"{TableEstudianteInscritoCursoFinalizadoState.players.length()}",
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


def main_table_usuarios_estudiantes_curso_finalizado(
        id_curso:str,
        detalle_c:DetalleCurso=DetalleCurso()
        ) -> rx.Component:
    
    return rx.fragment(
         rx.flex(
            #rx.divider(),
            card_detalle_curso_sobre_tabla(id_curso=id_curso,detalle_c=detalle_c),
            #rx.divider(),

                ),
      rx.flex(
            rx.cond(
                TableEstudianteInscritoCursoFinalizadoState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableEstudianteInscritoCursoFinalizadoState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableEstudianteInscritoCursoFinalizadoState.toggle_sort,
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
                on_change=TableEstudianteInscritoCursoFinalizadoState.set_sort_value,
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=TableEstudianteInscritoCursoFinalizadoState.setvar("search_value", ""),
                    display=rx.cond(TableEstudianteInscritoCursoFinalizadoState.search_value, "flex", "none"),
                ),
                value=TableEstudianteInscritoCursoFinalizadoState.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=TableEstudianteInscritoCursoFinalizadoState.set_search_value,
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
                    _header_cell("Nota", "hash"),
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
                    #TableEstudianteInscritoCursoFinalizadoState.get_current_page,
                    TableEstudianteInscritoCursoFinalizadoState.players,
                    lambda player, index: _show_player(player, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        _pagination_view(),
    )





#def mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id:int)->rx.Component:
def mostrar_lista_certificados_de_estudiante_dialogo_component(
        id_estudiante_inscrito:str,
        
        )->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.box(
                
                    rx.icon(
                        "file-down",
                        size=28,
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        
                        
                        #on_click=TableCertificadosEstudianteState.load_entries_detalle_certificado_de_estudiantes(id_estudiante_inscrito)
                        
                        
                        #on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
                    ),
                    #rx.heading("Lista de Estudiantes "),
            ),
                   
        ),
        rx.dialog.content(
            rx.text(f"{id_estudiante_inscrito}"),
            rx.text("mostrar_lista_certificados_de_estudiante_d"),

            #main_table_certificados_estudiante(),
            #main_table_usuarios_estudiantes(id_curso=id_curso,icon=icon,icon_color=icon_color,detalle_c=detalle_c),
           #rx.text(f"{Curso_id}"),
                    #rx.vstack(
                        #rx.dialog.close(
                            #rx.text(f"{Curso_id}"),
                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                            #card_estudiante_incritos(id_c=Curso_id),

                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                        #),
                    #edit_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                    #),
                                    
                                    
            #),
            
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        "Cerrar",
                        color_scheme="gray",
                        variant="soft",
                        #on_click=FormEditUserState.reset_de_atributos,
                    ),
                ),
                #rx.dialog.close(
                    #rx.button("Save"),
                #),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
        ),
        width="200px",
        collapsible=True,
    )


#def mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id:int)->rx.Component:
# def evaluar_estudiante_dialogo_component(
#                 id_historial:int,
#         nombre_completo_e:str
        
#         )->rx.Component:
#     #edieditar_user()          player
#     #FormEditUserState.editar_user(username)
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.box(
                
#                     rx.icon(
#                         "pencil-ruler",
#                         size=28,
#                         stroke_width=1.5,
#                         cursor="pointer",
#                         flex_shrink="0",
#                         on_click=FormNotaState.preparar_para_evaluar_estudiante(id_historial)
#                         #on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
#                     ),
#                     #rx.heading("Lista de Estudiantes "),
#             ),
                   
#         ),
#         rx.dialog.content(
#             #rx.text(f"{id_estudiante_inscrito}"),
#             card_evaluar_estudiante_nota(id_historial=id_historial,nombre_completo_e=nombre_completo_e),
#             #main_table_usuarios_estudiantes(id_curso=id_curso,icon=icon,icon_color=icon_color,detalle_c=detalle_c),
#             #main_table_usuarios_estudiantes(id_curso=id_curso,icon=icon,icon_color=icon_color,detalle_c=detalle_c),
#            #rx.text(f"{Curso_id}"),
#                     #rx.vstack(
#                         #rx.dialog.close(
#                             #rx.text(f"{Curso_id}"),
#                             #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
#                             #card_estudiante_incritos(id_c=Curso_id),

#                             #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
#                         #),
#                     #edit_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
#                     #),
                                    
                                    
#             #),
            
#             rx.flex(
#                 rx.dialog.close(
#                     rx.button(
#                         "Cerrar",
#                         color_scheme="gray",
#                         variant="soft",
#                         #on_click=FormEditUserState.reset_de_atributos,
#                     ),
#                 ),
#                 #rx.dialog.close(
#                     #rx.button("Save"),
#                 #),
#                 spacing="3",
#                 margin_top="16px",
#                 justify="end",
#             ),
#         ),
#         width="200px",
#         collapsible=True,
#     )

def card_evaluar_estudiante_nota(
        id_historial:int,
        nombre_completo_e:str
        )->rx.Component:
    return rx.card(
        rx.vstack(
            form_evaluacion(nombre_completo_e=nombre_completo_e),
            rx.flex(
                rx.avatar(src="/logo_i.png", width="100px", height="auto"),
                #rx.image(src=rx.get_upload_url(f"{detalle_c.nombre_logo}"), width="100px", height="auto"),
                rx.box(
                    rx.heading("Python I"),
                    rx.text(
                        "Lic Juan nogales - paralelo A"
                    ),
                ),
                spacing="2",
            ),
            #form_evaluacion(),
        ),
        #as_child=True,
    )
##############################################      finalizae curso

def finalizar_curso_dialog(id_curso:int) -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("folder-closed", size=26),
                rx.text("Archivar Curso", size="4"),
            ),
        ),
        rx.dialog.content(
            rx.dialog.title(
                "Esta seguro de Cerrar el Curso?",
            ),
            rx.dialog.description(
                "La Accion que realize no sera reversible, verifique las notas de los estudiantes",
            ),
            rx.form(
                rx.flex(
                    
                    rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        rx.dialog.close(
                            rx.button(
                                "Cerrar Acta", type="submit"
                            ),
                        ),
                        spacing="3",
                        justify="end",
                    ),
                    direction="column",
                    spacing="4",
                ),
                on_submit=TableEstudianteInscritoCursoFinalizadoState.cerrar_curso(),
                reset_on_submit=False,
            ),
            max_width="450px",
        ),
    )