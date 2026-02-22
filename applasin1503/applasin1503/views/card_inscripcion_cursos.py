import reflex as rx


#from ..backend.backend import State
#from ..backend.data_items import teams_dict, position_dict, college_dict
#from ..components.item_badges import _selected_item_badge, _unselected_item_badge

from ..backend.login_state import LoginState

from ..components.item_badges_cursos import _selected_item_badge, _unselected_item_badge

#from ..backend.backend import State
from typing import List, Dict

from reflex.components.radix.themes.base import (
    LiteralAccentColor,
)




#from .card_pago_efectivo import mostrar_detalle_seleccion_usuario,formulario_pago_efectivo
from .card_pago_electronico import buscar_deposito
from ..backend.form_create_user_state import FormCreateUserState

from ..backend.inscripcion_cursos_state import IncripcionCursosState

#from ..backend.pago_efectivo_state import PagoEfectivoState
from ..model.song_model import SongModel
from ..backend.tabla_cursos_state import TableCursosState


def contenedor_Cursos()->rx.Component:            #######
    return rx.flex(
        #opciones_despues_de_crear_usuario(),
        #formulario_inscripcion_a_cursos(),
        
        #card_seleccion_de_estudiante(),
        #mostrar_detalle_seleccion_usuario(),
        card_seleccion_de_estudiante_inscripcion_cursos(),
        #mostrar_detalle_seleccion_usuario(),

        #opciones_de_inscripcion_a_cursos(),
        incribir_a_cursos(),
        
        spacing="2",
        direction="column",

        width="100%",
        #direction="column",
        #spacing="4",
        #justify='center',
        #align='center',

        color=rx.color_mode_cond(light="black", dark="white"),
    )

def incribir_a_cursos()->rx.Component:      ###########
    return rx.flex(
        _items_selector_cursos(),
        mostrar_detalle_agregar_curso(),
       # notificacion_despues_de_cada_accion(),

            # rx.cond(
            #     True,
            #     rx.flex(
                    
            #         rx.form.submit(
            #             rx.button("Agregar Estudiantes a Cursos"),
            #             as_child=True,
            #             #width="100%",
            #         ),
            #         direction="column",
            #         spacing="2",
            #     ),
            # ),
            rx.form.root(
                rx.form.submit(
                        rx.cond(
                                    True,
                                    #rx.chakra.spinner(color="red",size="xs"),
                                    rx.button(
                                        "Agregar Estudiantes a Cursos",
                                        disabled=IncripcionCursosState.validate_fields,
                                        #width="30vw"
                                        on_click=rx.toast.success(f'se ha completado la Inscripción !'),
                                    ),
                                    
                                ),
                        as_child=True, 
                    ),

        
            # rx.cond(
            #     False,
            #     rx.flex(
                    
            #         rx.form.submit(
            #             rx.button("Guardar cambios"),
            #             as_child=True,
            #             #width="100%",
            #         ),
            #         direction="column",
            #         spacing="2",
            #     ),
            # ),
            #on_submit=lambda form_data: rx.window_alert(                    form_data.to_string()                ),
            on_submit=IncripcionCursosState.crear_nueva_inscripcion,
            reset_on_submit=True,
        ),
        spacing="2",
        direction="column",
    )

def opciones_de_inscripcion_a_cursos()->rx.Component:
    return rx.vstack(
        
        rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger("Agregar", value="table"),
                _tabs_trigger("Editar",  value="editar"),
                _tabs_trigger("Quitar",  value="quitar"),
            ),
            rx.tabs.content(
                incribir_a_cursos(),
                                   
                margin_top="1em",
                value="table",
            ),
            
            rx.tabs.content(
                incribir_a_cursos(),
                #rx.text("Editar"),
                margin_top="1em",
                value="editar",
            ),

            rx.tabs.content(
                #quitar_cursos_del_estudiante(),
                margin_top="1em",
                value="quitar",
            ),
            default_value="table",
            width="100%",
        ),
        width="100%",
        #spacing="6",
        #padding_x=["1.5em", "1.5em", "3em", "5em"],
        #padding_y=["1.25em", "1.25em", "2em"],
    )

##############################
# def quitar_cursos_del_estudiante()->rx.Component:
#     return rx.box(
#         rx.flex(
#             _items_selector("positions", IncripcionCursosState.position_dict),
#                 mostrar_detalle_quitar_curso_al_instructor(),
#                     rx.form.submit(
#                         rx.button("Actualizar Habilitacion de Curso"),
#                         as_child=True,
#                         #width="100%",
#                     ),
#                     direction="column",
#                     spacing="2",
#         ),
#         width="100%",
#     )


def mostrar_detalle_quitar_curso_al_instructor()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        "Authorized",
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
                rx.data_list.label("CI"),
                rx.data_list.value(f"vvvvvv"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Name"),
                rx.data_list.value(f"dddddd"),
                align="center",
            ),
            
        ),
        width="100%",
    ),
          
# #############
# def formulario_inscripcion_a_cursos____5555()->rx.Component:
#     return rx.vstack(
#         #rx.vstack(
#                     card_seleccion_de_estudiante(),
#                     #mostrar_detalle_seleccion_usuario(),
            
                                
#                     #formulario_pago_efectivo(),
#                    # spacing="2",
#                 #),
               
#                 #margin_top="1em", 
#     )


def _tabs_trigger_ppp(text: str, icon: str, value: str):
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
def _tabs_trigger(text: str, value: str):
    return rx.tabs.trigger(
        rx.hstack(
            #rx.icon(icon, size=24),
            #rx.icon(icon, size=20),
            #rx.heading(text, size="5"),
            rx.heading(text, size="4"),
            #spacing="2",
            spacing="1",
            align="center",
            width="100%",
        ),
        value=value,
    )

##########################
def mostrar_detalle_agregar_curso()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        "Estudiante",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            
            rx.data_list.item(
                rx.data_list.label("C.I."),
                rx.data_list.value(f"{(IncripcionCursosState.ci)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre"),
                rx.data_list.value(f"{(IncripcionCursosState.nombre_completo)}"),
                align="center",
            ),
            
            rx.divider(width="100%"),
            rx.data_list.item(
                rx.data_list.label("Monto a Pagar"),
                rx.data_list.value(f" ({(IncripcionCursosState.selected_items.length()*230)})"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Cursos"),
                rx.data_list.value(f" ({(IncripcionCursosState.selected_items)})"),
                align="center",
            ),
        ),
        width="100%",
    ),


##########################
def mostrar_detalle_seleccion_estudiante()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        IncripcionCursosState.tipo_u,
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            
            rx.data_list.item(
                rx.data_list.label("C.I."),
                rx.data_list.value(f"{(IncripcionCursosState.ci)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre:"),
                rx.data_list.value(f"{(IncripcionCursosState.nombre_completo)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Cursos Inscritos:"),
                rx.data_list.value(
                    rx.flex(
                            rx.foreach(
                                IncripcionCursosState.dic_cursos_estudiante_seleccionado_cadena[IncripcionCursosState.id_estudiante_seleccionado],
                                lambda aa: rx.badge(
                                    aa,
                                    variant="soft",
                                    radius="full",
                                ),
                                
                            ),
                            wrap="wrap",
                    ),
                ),
                align="center",
            ),
            
        ),
        width="100%",
    ),



####################
#edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
#persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str) -> rx.Component:
    
def card_song(id_estudiante:int,nombre:str,paterno:str,materno:str,ci:str,tipo_u:str) -> rx.Component:
  
    return rx.card(
        rx.flex(
            rx.flex(
                rx.avatar(fallback=f"{nombre[0:1]}{paterno[0:1]}{materno[0:1]}"),
                rx.flex(
                    rx.text(f'{nombre} {paterno} {materno}', size="2", weight="bold"),
                    rx.text(
                        "C.I. "+ci, size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                rx.data_list.value(
                    rx.badge(
                        tipo_u,
                        variant="soft",
                        radius="full",
                    ),
                ),
                rx.icon(tag="chevron_right"),
                align_items="center",
            ),
            justify="between",
            
        ),
        width="100%",
        on_click=IncripcionCursosState.cambiar_nombre(*(id_estudiante,f'{LoginState.id_login}',nombre,paterno,materno,ci,tipo_u)),
        _hover={
            "cursor": "pointer",
        },
    )


def card_seleccion_de_estudiante_inscripcion_cursos():
    #PagoEfectivoState.cagar_lista()
    return rx.card(
        rx.flex(
            rx.popover.root(
                rx.popover.trigger(
                    rx.button(
                        rx.icon("plus", size=16),
                        "Seleccionar Estudiante",
                        variant="soft",
                        size="2",
                        #on_click=on_click,
                        color_scheme="green",
                        cursor="pointer",
                        #rx.button("Seleccionar Estudiante", variant="soft"),
                    ),
                ),
                rx.popover.content(
                    rx.hstack(
                        rx.text("Estudiante"),
                        rx.input(
                            rx.input.slot(rx.icon("search")),
                            rx.input.slot(
                                rx.icon("x"),
                                justify="end",
                                cursor="pointer",
                                on_click=IncripcionCursosState.setvar("search_value", ""),
                                display=rx.cond(IncripcionCursosState.search_value, "flex", "none"),
                            ),
                            value=IncripcionCursosState.search_value,
                            placeholder="Buscar a Estudiante...",
                            size="3",
                            max_width="250px",
                            width="100%",
                            variant="surface",
                            color_scheme="gray",
                            on_change=IncripcionCursosState.set_search_value,
                            #on_change=IncripcionCursosState.obtener_lista_estudiantes_33(),
                            
                        ),
                    ),
                    
                
                    rx.cond(
                        #IncripcionCursosState.verifiacar_si_son_iguales(),
                        #IncripcionCursosState.search_value!="" & ~IncripcionCursosState.lista_estudiantes_vacia(),
                        #IncripcionCursosState.lista_estudiantes_no_vacia,
                        True,
                        rx.flex(
                            rx.scroll_area(
                                rx.flex(
                                    
                                    rx.foreach(
                                        IncripcionCursosState.filtered_sorted_items,
                                        #IncripcionCursosState.obtener_lista_estudiantes,
                                        #IncripcionCursosState.getListaEstudiantes,
                                        lambda x:rx.popover.close(card_song(id_estudiante=x.id,nombre=x.nombre,paterno=x.paterno,materno=x.materno,ci=x.ci,tipo_u=x.tipo_u),),
                                    ),
                                    direction="column",
                                    spacing="1",
                                ),
                                scrollbars="vertical",
                                width=["100%", "100%", "100%", "100%"],
                                style={"height": 350},
                                #height=["100%", "100%", "100%", "calc(100vh - 500px)"],
                                #type="scroll",
                                #type="hover",
                                #type="always",
                            ),
                            # rx.cond(
                            #     IncripcionCursosState.estudiante_selecionado,
                            #     rx.box(
                            #         mostrar_detalle_seleccion_estudiante(),
                            #     ),
                            # ),
                            spacing="2",
                            direction="column",

                        ),
                    ),
                ),
            ),
            rx.cond(
                        IncripcionCursosState.estudiante_selecionado,
                        rx.box(
                            mostrar_detalle_seleccion_estudiante(),
                        ),
                    ),
            
            
            direction="column",
            spacing="3",
            # flex_direction=[
            #                 "column",
            #                 "column",
            #                 "column",
            #             ],
        ),
        
        width="100%",
        #style={"maxWidth": 500},
    )
###############333


##############################################
def card_detalle_curso(llave:str)->rx.Component:
    paquete=llave.split("-")[0]
    instructor=llave.split("-")[1]
    paralelo=llave.split("-")[2]
    
    #inscritos=BasicChipsState.paquete_horario_iscritos_dic[llave]
    return rx.badge(
            rx.box(
                rx.hstack(
                    rx.avatar(fallback=f"{paquete[0]}", radius="full"),
                    rx.box(
                        rx.heading(paquete,size='1'),
                        rx.text(instructor,size='1'),
                        rx.text(f"{paralelo} ",size='1'),
                    ),
                    align="center"
                ),
                

            ),
            #f"{paquete}  {laboratorio}",
            #color_scheme=BasicChipsState.paquete_horario_color_dict[llave]
    ),
def _selected_item_badge_curso(   item: str) -> rx.Component:
    return rx.badge(
        card_detalle_curso(item),
        rx.icon("x", size=18),
        color_scheme=IncripcionCursosState.dic_cursos_vigente_detalle_color[item],
        **badge_props,
        on_click=lambda: IncripcionCursosState.remove_selected(item),
    )

def _unselected_item_badge_curso(    item: str) -> rx.Component:
    return rx.cond(
        IncripcionCursosState.selected_items.contains(item),
        rx.fragment(),
        rx.badge(
            card_detalle_curso(item),
            rx.icon("plus", size=18),
            color_scheme=IncripcionCursosState.dic_cursos_vigente_detalle_color[item],
            **badge_props,
            on_click=lambda: IncripcionCursosState.add_selected(item),
        ),
    )
def cursos_iscritos_badge(    item: str) -> rx.Component:
    return rx.badge(
            card_detalle_curso(item),
            #rx.icon("plus", size=18),
            #color_scheme=IncripcionCursosState.dic_cursos_vigente_detalle_color[item],
            **badge_props,
            #on_click=lambda: IncripcionCursosState.add_selected(item),
        ),
    
def _items_selector_cursos() -> rx.Component:
    return rx.vstack(
        rx.flex(
            rx.hstack(
                rx.text(f"Se seleccionó ({(IncripcionCursosState.selected_items.length())}) Cursos"),
                #_add_imput_buscar(),
                spacing="2",
                justify="end",
                width="100%",
                ),
            # rx.hstack(
                
            #     # _add_all_button(IncripcionCursosState.add_all_selected(item)),
            #     # _clear_button(IncripcionCursosState.clear_selected(item)),
            #     # _random_button(IncripcionCursosState.random_selected(item)),
            #     spacing="2",
            #     justify="end",
            #     width="100%",
            # ),
            #direction="row",
            direction="column",
            spacing="2",
            align="center",
            width="100%",
        ),
        rx.flex(
            rx.foreach(
                IncripcionCursosState.selected_items,
                lambda aa: _selected_item_badge_curso(aa),
            ),
            wrap="wrap",
        ),
        rx.divider(),
        rx.flex(
            rx.foreach(
                IncripcionCursosState.un_selected_items,
                lambda aa: _unselected_item_badge_curso(aa),
                
            ),
            wrap="wrap",
        ),
        width="100%",
    )


def _add_imput_buscar() -> rx.Component:
    return rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=IncripcionCursosState.setvar("search_value", ""),
                    display=rx.cond(IncripcionCursosState.search_value, "flex", "none"),
                ),
                value=IncripcionCursosState.search_value,
                placeholder="Buscar...",
                size="2",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=IncripcionCursosState.set_search_value,
            ),

def _add_all_button(on_click: callable) -> rx.Component:
    return rx.button(
        rx.icon("plus", size=16),
        "Add All",
        variant="soft",
        size="2",
        on_click=on_click,
        color_scheme="green",
        cursor="pointer",
    )


def _clear_button(on_click: callable) -> rx.Component:
    return rx.button(
        rx.icon("trash", size=16),
        "Clear",
        variant="soft",
        size="2",
        on_click=on_click,
        color_scheme="tomato",
        cursor="pointer",
    )


def _random_button(on_click: callable) -> rx.Component:
    return rx.button(
        rx.icon("shuffle", size=16),
        variant="soft",
        size="2",
        on_click=on_click,
        color_scheme="gray",
        cursor="pointer",
    )


#######################
##########
def notificacion_despues_de_cada_accion()->rx.Component:
    return  rx.cond(
                            True,#~(FormCreateUserState.error_save_user),###############33  revisar
                                    rx.callout(
                                        f"Se ha guardardado al Usuario con C.I.: {FormCreateUserState.ci_save} *******",
                                        icon="info",
                                        color_scheme="green",
                                        role="alert",
                                        #style={"margin_top": "10px"}
                                    ),
                             
                        ),

                    ##############################3


###################### badge

# def _get_item_color(
#     item: str, items_dict: Dict[str, LiteralAccentColor]
# ) -> rx.Component:
#     return rx.match(
#         item, *[(t, items_dict.get(t, "blue")) for t in items_dict.keys()], "blue"
#     )


badge_props = {
    "radius": "full",
    "variant": "surface",
    "size": "3",
    "margin": "5px",
    "cursor": "pointer",
    "style": {"_hover": {"opacity": 0.75}},
}


# def _selected_item_badge(
#     item_name: str, items_dict: Dict[str, LiteralAccentColor], item: str
# ) -> rx.Component:
#     return rx.badge(
#         item,
#         rx.icon("x", size=18),
#         #color_scheme=_get_item_color(item, items_dict),
#         **badge_props,
#         on_click=lambda: IncripcionCursosState.remove_selected(item_name, item),
#     )


# def _unselected_item_badge(
#     item_name: str, items_dict: Dict[str, LiteralAccentColor], items: List
# ) -> rx.Component:
#     return rx.cond(
#         IncripcionCursosState.selected_items[item_name].contains(items[0]),
#         rx.box(),
#         rx.badge(
#             items[0],
#             rx.icon("plus", size=18),
#             #color_scheme=_get_item_color(items[0], items_dict),
#             **badge_props,
#             on_click=lambda: IncripcionCursosState.add_selected(item_name, items[0]),
#         ),
#     )


# def _badge(text: str, color_scheme: LiteralAccentColor) -> rx.Component:
#     return rx.badge(
#         text, color_scheme=color_scheme, radius="large", variant="surface", size="3"
#     )


# def item_badge(item: str, item_dict: Dict[str, LiteralAccentColor]) -> rx.Component:
#     return rx.match(
#         item,
#         *[(t, _badge(t, item_dict.get(t, "blue"))) for t in item_dict.keys()],
#         _badge("item", "blue"),
#     )


#############  personalizando cursos item

def detallede_de_cursos_para_badge(item:str)->rx.Component:
    return rx.flex(
                rx.avatar(fallback="25"),
                rx.flex(
                    rx.text(f"Python I {item}", size="2", weight="bold"),
                    rx.text(
                        "Inicia: 20:10:2024", size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),