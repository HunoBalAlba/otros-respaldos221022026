import reflex as rx
from ..backend.tabla_usuario_e_state import TableUsuarioEstudianteState
from ..model.p_u_estudiante_model import EstudianteUsuarioPersona
from ..backend.data_items import teams_dict, position_dict,tipo_usuario_dict
#from ..components.item_badges import item_badge
from ..components.item_badges import item_badge
from ..backend.form_edit_user_state import FormEditUserState
from ..backend.login_state import LoginState
from ..views.card_edit_user import editar_usuario_form
from ..views.card_tabla_certificado_estudiante import card_certificados_tabla_estudiante


from ..views.tabla_estudiantes_inscritos import mostrar_lista_certificados_de_estudiante_dialogo_component


def _header_cell(text: str, icon: str) -> rx.Component:
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            spacing="2",
        ),
    )


def _show_player(player: EstudianteUsuarioPersona, index: int) -> rx.Component:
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
        rx.table.row_header_cell(rx.box(rx.text(player.paterno),rx.text(player.materno))),
        rx.table.row_header_cell(player.nombre),
        #rx.table.cell(player.paterno),
        #rx.table.cell(item_badge(player.position, position_dict)),
        #rx.table.cell(player.age),
        #rx.table.cell(f"{TableUsuarioEstudianteState.page_number} of {TableUsuarioEstudianteState.total_pages} {TableUsuarioEstudianteState.page_number}"),
        #rx.table.cell(rx.code(TableUsuarioEstudianteState.page_number)),
        #rx.table.cell(player.materno+f"{TableUsuarioEstudianteState.page_number} - {TableUsuarioEstudianteState.total_pages}"),
        rx.table.cell(item_badge(player.tipo_u, tipo_usuario_dict)),
        #rx.table.cell(player.celular),

        rx.table.cell(
            #rx.fragment(
            #delete_user_dialogo_component(user.nombre,user.persona_id)
            rx.hstack(
                #delete_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),

                #edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
                #edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
                delete_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),

                edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
                mostrar_certificados_de_estudiante_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),

                rx.cond(
                            LoginState.tipo_usuario=='a',
                            rx.fragment(
                                rx.badge(
                                    mostrar_lista_certificados_de_estudiante_dialogo_component(id_estudiante_inscrito=player.id),
                                ),
                            ),
                        ),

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
                rx.code(TableUsuarioEstudianteState.page_number),
                f" of {TableUsuarioEstudianteState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=TableUsuarioEstudianteState.first_page,
                    opacity=rx.cond(TableUsuarioEstudianteState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableUsuarioEstudianteState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=TableUsuarioEstudianteState.prev_page,
                    opacity=rx.cond(TableUsuarioEstudianteState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(TableUsuarioEstudianteState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=TableUsuarioEstudianteState.next_page,
                    opacity=rx.cond(TableUsuarioEstudianteState.page_number == TableUsuarioEstudianteState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableUsuarioEstudianteState.page_number == TableUsuarioEstudianteState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=TableUsuarioEstudianteState.last_page,
                    opacity=rx.cond(TableUsuarioEstudianteState.page_number == TableUsuarioEstudianteState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        TableUsuarioEstudianteState.page_number == TableUsuarioEstudianteState.total_pages, "gray", "accent"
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


def main_table_usuarios_e() -> rx.Component:
    return rx.fragment(
        rx.flex(
            rx.cond(
                TableUsuarioEstudianteState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableUsuarioEstudianteState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=TableUsuarioEstudianteState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "nombre", "paterno", "materno", "ci"
                ],
                placeholder="Sort By: Name",
                size="3",
                on_change=TableUsuarioEstudianteState.set_sort_value,
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=TableUsuarioEstudianteState.setvar("search_value", ""),
                    display=rx.cond(TableUsuarioEstudianteState.search_value, "flex", "none"),
                ),
                value=TableUsuarioEstudianteState.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=TableUsuarioEstudianteState.set_search_value,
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
                    #_header_cell("Primer Apellido", "shield-half"),
                    #_header_cell("Segundo Apellido", "hash"),
                    #_header_cell("Position", "person-standing"),
                    #_header_cell("Age", "user"),
                    #_header_cell("Height", "ruler"),
                    #_header_cell("Weight", "weight"),
                    _header_cell("Tipo de Usuario", "graduation-cap"),
                    #_header_cell("Celular", "dollar-sign"),
                    _header_cell('Accion', "notebook-pen")
                ),
            ),
            rx.table.body(
                rx.foreach(
                    TableUsuarioEstudianteState.get_current_page,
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
                        on_click=TableUsuarioEstudianteState.delete_user_by_id_persona(persona_id,f'{LoginState.id_login}'),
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
def mostrar_certificados_de_estudiante_dialogo_component(persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str)->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.dialog.root(
        rx.dialog.trigger(
                    rx.icon(
                        "file-text",
                        size=28,
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        #on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
                    ),
                   
        ),
        rx.dialog.content(
           
                    #rx.vstack(
                        rx.dialog.close(
                            #rx.text("hola"),
                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                            
                            
                            card_certificados_tabla_estudiante(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),


                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                        #),
                    #edit_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                    ),
                                    
                                    
            #),
            
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        "Cerrar",
                        color_scheme="gray",
                        variant="soft",
                        on_click=FormEditUserState.reset_de_atributos,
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
                        on_click=FormEditUserState.reset_de_atributos,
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

