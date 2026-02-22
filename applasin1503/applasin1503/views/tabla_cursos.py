import reflex as rx
from ..backend.tabla_cursos_state import TableCursosState
from ..model.detalle_curso_model import DetalleCurso
from ..backend.data_items import teams_dict, position_dict,tipo_usuario_dict,modalidad_dic,estado_curso_dic
from ..components.item_badges import item_badge

from ..backend.form_edit_user_state import FormEditUserState
from ..backend.login_state import LoginState
from ..views.card_edit_user import editar_usuario_form
#from ..views.card_tabla_certificado_estudiante import card_certificados_tabla_estudiante

from .tabla_estudiantes_inscritos_curso_finalizado import main_table_usuarios_estudiantes_curso_finalizado
from ..backend.tabla_estudiantes_inscritos_curso_finnalizsdo_state import TableEstudianteInscritoCursoFinalizadoState

from ..views.table_horario_editar import main_table_panel

from ..views.stats_cards import mostrar_lista_estudiante_en_el_curso_dialogo_component

def _header_cell(text: str, icon: str) -> rx.Component:
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            spacing="2",
        ),
    )

def mostrar_horario_del_curso(horario:str):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon(
                        "calendar-check-2",
                        size=28,
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        #on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
                    ),),
        rx.dialog.content(
            rx.dialog.title("horario"),
            rx.dialog.description(
                "The following users have access to this project."
            ),
            rx.inset(
                rx.text(f"{horario}"),
                main_table_panel(),
            ),
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        "Close",
                        variant="soft",
                        color_scheme="gray",
                    ),
                ),
                spacing="3",
                justify="end",
            ),
        ),
    )
def _show_player(player: DetalleCurso, index: int) -> rx.Component:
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
            rx.box(
                rx.hstack(
                    #rx.image(src="/logo_i.png", width="50px", height="auto"),
                    rx.image(src=rx.get_upload_url(f"{player.nombre_logo}"), width="50px", height="auto"),
                    rx.vstack(
                        rx.heading(player.titulo, size="2"),
                        rx.text(player.nivel,size='2')
                    )
                ),
                
            )
        ),
        rx.table.row_header_cell(
            rx.vstack(
                rx.text(f"{player.paterno} {player.materno}"),
                rx.text(f"{player.nombre_i}"),
            )),
        # rx.table.cell(
        #     rx.vstack(
        #         mostrar_horario_del_curso(player.horario),
        #         #rx.text(f"{player.horario}"),
        #         #rx.text(player.dias),
        #     ),
        # ),
        rx.table.cell(item_badge(player.modalidad, modalidad_dic)),
        #rx.table.cell(player.age),
        #rx.table.cell(f"{TableCursosState.page_number} of {TableCursosState.total_pages} {TableCursosState.page_number}"),
        #rx.table.cell(rx.code(TableCursosState.page_number)),
        #rx.table.cell(player.materno+f"{TableCursosState.page_number} - {TableCursosState.total_pages}"),
        rx.table.cell(item_badge(player.estado, estado_curso_dic)),
        #rx.table.cell(player.celular),

        rx.table.cell(
            #rx.fragment(
            #delete_user_dialogo_component(user.nombre,user.persona_id)
            rx.hstack(
                #delete_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
                #rx.button("..."),
                
                mostrar_lista_estudiante_en_el_curso_dialogo_component_finalizado(id_curso=player.id,detalle_c=player),
                #mostrar_lista_estudiante_en_el_curso_dialogo_component(id_curso=player.id,detalle_c=player)
                
                
                
                #mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id=player.id),
                #mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id=player.id),

                #edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
                #edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
                #delete_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),

                #edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
                #mostrar_certificados_de_estudiante_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),

                #menu_opciones_de_usuario(player.nombre,player.persona_id),
            ),
              
        ),

        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )


def _pagination_view() -> rx.Component:
    return (
        rx.hstack(
            rx.text(
                "Page ",
                rx.code(TableCursosState.page_number),
                f" of {TableCursosState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=TableCursosState.first_page,
                    opacity=rx.cond(TableCursosState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableCursosState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=TableCursosState.prev_page,
                    opacity=rx.cond(TableCursosState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableCursosState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=TableCursosState.next_page,
                    opacity=rx.cond(TableCursosState.page_number == TableCursosState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableCursosState.page_number == TableCursosState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=TableCursosState.last_page,
                    opacity=rx.cond(TableCursosState.page_number == TableCursosState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableCursosState.page_number == TableCursosState.total_pages, "gray", "accent"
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


def main_table_cursos_finalizados() -> rx.Component:
    return rx.fragment(
        rx.flex(
            rx.cond(
                TableCursosState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableCursosState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableCursosState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "fecha_inicio", "modalidad", "estado","titulo","nivel"
                ],
                placeholder="Sort By: Name",
                size="3",
                on_change=TableCursosState.set_sort_value,
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=TableCursosState.setvar("search_value", ""),
                    display=rx.cond(TableCursosState.search_value, "flex", "none"),
                ),
                value=TableCursosState.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=TableCursosState.set_search_value,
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
                    _header_cell("Paquete", "square-user-round"),
                    _header_cell("Instructor", "shield-half"),

                    #_header_cell("Horario", "shield-half"),
                    _header_cell("Modalidad", "hash"),
                    #_header_cell("Position", "person-standing"),
                    #_header_cell("Age", "user"),
                    #_header_cell("Height", "ruler"),
                    #_header_cell("Weight", "weight"),
                    _header_cell("Estado", "graduation-cap"),
                    #_header_cell("Celular", "dollar-sign"),
                    _header_cell('Accion', "notebook-pen")
                ),
            ),
            rx.table.body(
                rx.foreach(
                    TableCursosState.get_current_page,
                    lambda player, index: _show_player(player, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        _pagination_view(),
    )

##############################

#player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),

def delete_user_dialogo_component(persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
    return rx.dialog.root(
        #rx.dialog.trigger(rx.button(rx.icon('trash-2'))),
        rx.dialog.trigger(
            #rx.button("Eliminar")),
            rx.icon(
                        #"arrow-down-a-z",
                        "trash",
                        size=28,
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        #on_click=TableStateUsers.toggle_sort,
                    ),),
        rx.dialog.content(
            rx.dialog.title('Eliminar Usuario'),
            rx.text(f"{LoginState.id_login}"),
            rx.dialog.description(f'está seguro de querer eliminar el usuario  {username}   id= {persona_id}           admin: {LoginState.id_login}'),
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        'Cancelar',
                        color_scheme='gray',
                        variant='soft'
                    ),
                ),
                rx.dialog.close(
                    
                    rx.button('Confirmar',
                        on_click=TableCursosState.delete_user_by_id_persona(persona_id,f'{LoginState.id_login}'),
                        color_scheme="red",
                        variant="soft",
                    ),

                ),
                spacing="3",
                margin_top="16px",
                justify="end",
            )
        )
    )


########################################## dialog form editar admin

#item.persona_id,item.nombre,item.paterno,item.materno,item.ci,item.username,item.email,item.celular
#def edit_user_dialogo_component(persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
# def mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id:int)->rx.Component:
#     #edieditar_user()          player
#     #FormEditUserState.editar_user(username)
#     return rx.dialog.root(
#         rx.dialog.trigger(
#                     rx.icon(
#                         "users",
#                         size=28,
#                         stroke_width=1.5,
#                         cursor="pointer",
#                         flex_shrink="0",
#                         #on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
#                     ),
                   
#         ),
#         rx.dialog.content(
#             #main_table_usuarios_estudiantes(id_detalle_curso=Curso_id),
#            rx.text(f"{Curso_id}"),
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

def edit_user_dialogo_component(persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.dialog.root(

        rx.dialog.trigger(
                    rx.icon(
                        "pencil",
                        size=28,
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
                    ),
                   
        ),
        rx.dialog.content(
           
                    rx.vstack(
                        rx.dialog.close(
                            #rx.text("hola"),
                            editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                        
                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                        ),
                    #edit_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                    ),
                                    
                                    
            #),
            
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        "Cerrar",
                        color_scheme="gray",
                        variant="soft",
                        on_click=TableCursosState.reset_de_atributos,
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



def menu_opciones_de_usuario(username:str,id_p:int):
#def menu_opciones_de_usuario(username:str,id_p:int)->rx.Component:
    return rx.menu.root(
        rx.menu.trigger(
            rx.button("Opciones", variant="soft",size="2"),
        ),
        rx.menu.content(
            #rx.menu.item("Editar",on_click=rx.redirect(""),),
            #edit_user_dialog_component(username,id_p),
            rx.menu.item("Editar"),
            rx.menu.separator(),
            rx.menu.item("Archive"),
            rx.menu.sub(
                rx.menu.sub_trigger("More"),
                rx.menu.sub_content(
                    rx.menu.item("Move to project…"),
                    rx.menu.item("Move to folder…"),
                    rx.menu.separator(),
                    rx.menu.item("Advanced options…"),
                ),
            ),
            rx.menu.separator(),
            rx.menu.item("Share"),
            rx.menu.item("Add to favorites"),
            #rx.menu.separator(),
            #rx.box(
                #rx.menu.item("Delete ", color="red",on_click=eliminar_una_fila_usuarios(username,id_p)),
                #delete_user_dialogo_component(username,id_p)
            #),
            
        ),
        hide_when_detached=True,
        size="2"
    )

def card_estudiante_incritos(id_c:int)->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("id"),
                rx.data_list.value(
                    rx.badge(
                        f"{id_c}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("ID"),
                rx.data_list.value(rx.code("U-474747")),
            ),
            rx.data_list.item(
                rx.data_list.label("Name"),
                rx.data_list.value("Developer Success"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Email"),
                rx.data_list.value(
                    rx.link(
                        "success@reflex.dev",
                        href="mailto:success@reflex.dev",
                    ),
                ),
            ),
            rx.data_list.item(
                rx.data_list.label("Company"),
                rx.data_list.value(
                    rx.link(
                        "Reflex",
                        href="https://reflex.dev",
                    ),
                ),
            ),
        ),
    ),

##########################################################          dialog para mostrar la tabla de estudiantes

def mostrar_lista_estudiante_en_el_curso_dialogo_component_finalizado(
        id_curso:str,
        detalle_c:DetalleCurso=DetalleCurso()
        )->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.box(
                
                    rx.icon(
                        "book-user",
                        size=28,
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        on_click=TableEstudianteInscritoCursoFinalizadoState.load_entries_detalleEstudianteInscrito_curso_finalizado(id_curso)
                        #on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
                    ),
                    #rx.heading("Lista de Estudiantes "),
            ),
                   
        ),
        rx.dialog.content(
            rx.vstack(
                main_table_usuarios_estudiantes_curso_finalizado(id_curso=id_curso,detalle_c=detalle_c),
                #rx.button(   "Cerrar Acta"),
                #finalizar_curso_dialog(id_curso=id_curso),
            ),
            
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