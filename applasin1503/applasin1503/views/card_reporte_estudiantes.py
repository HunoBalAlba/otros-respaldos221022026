import reflex as rx


from ..backend.backend import State
from ..backend.data_items import teams_dict, position_dict, college_dict
#from ..components.item_badges import _selected_item_badge, _unselected_item_badge

from ..backend.login_state import LoginState


from ..backend.backend import State
from typing import List, Dict

from reflex.components.radix.themes.base import (
    LiteralAccentColor,
)




from .card_pago_efectivo import mostrar_detalle_seleccion_usuario,formulario_pago_efectivo
from .card_pago_electronico import buscar_deposito
from ..backend.form_create_user_state import FormCreateUserState

from ..backend.reporte_seleccion_estudiante_state import ReporteSeleccionEstudianteState

#from ..backend.pago_efectivo_state import PagoEfectivoState
from ..model.song_model import SongModel


def contenedor_reporte_seleccion_estudiantes()->rx.Component:
    return rx.box(
        #opciones_despues_de_crear_usuario(),
        #formulario_inscripcion_a_cursos(),
        
        #card_seleccion_de_estudiante(),
        #mostrar_detalle_seleccion_usuario(),
        card_seleccion_de_estudiante(),
        mostrar_detalle_seleccion_usuario(),

        #opciones_de_inscripcion_a_cursos(),

        
        
        width="100%",
        direction="column",
        spacing="4",
        justify='center',
        align='center',

        color=rx.color_mode_cond(light="black", dark="white"),
    )

def incribir_a_cursos()->rx.Component:
    return rx.vstack(
        _items_selector("positions", Data_items.position_dict),
        mostrar_detalle_agregar_curso(),
        notificacion_despues_de_cada_accion(),

            rx.cond(
                True,
                rx.flex(
                    
                    rx.form.submit(
                        rx.button("Agregar Estudiantes a Cursos"),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
            ),

        
            rx.cond(
                False,
                rx.flex(
                    
                    rx.form.submit(
                        rx.button("Guardar cambios"),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
            ),
                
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
                quitar_cursos_del_estudiante(),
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
def quitar_cursos_del_estudiante()->rx.Component:
    return rx.box(
        rx.flex(
            _items_selector("positions", Data_items.position_dict),
                mostrar_detalle_quitar_curso_al_instructor(),
                    rx.form.submit(
                        rx.button("Actualizar Habilitacion de Curso"),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
        ),
        width="100%",
    )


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
          
#############
def formulario_inscripcion_a_cursos____5555()->rx.Component:
    return rx.vstack(
        #rx.vstack(
                    card_seleccion_de_estudiante(),
                    mostrar_detalle_seleccion_usuario(),
            
                                
                    #formulario_pago_efectivo(),
                   # spacing="2",
                #),
               
                #margin_top="1em", 
    )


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
                rx.data_list.value(f"{(ReporteSeleccionEstudianteState.ci)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre"),
                rx.data_list.value(f"{(ReporteSeleccionEstudianteState.nombre_completo)}"),
                align="center",
            ),
            
            rx.divider(width="100%"),
            rx.data_list.item(
                rx.data_list.label("Monto a Pagar"),
                rx.data_list.value(f" ({(State.selected_items["positions"].length()*230)})"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Cursos"),
                rx.data_list.value(f" ({(State.selected_items["positions"])})"),
                align="center",
            ),
        ),
        width="100%",
    ),


##########################
def mostrar_detalle_seleccion_usuario()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        ReporteSeleccionEstudianteState.tipo_u,
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            
            rx.data_list.item(
                rx.data_list.label("C.I."),
                rx.data_list.value(f"{(ReporteSeleccionEstudianteState.ci)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre:"),
                rx.data_list.value(f"{(ReporteSeleccionEstudianteState.nombre_completo)}"),
                align="center",
            ),
            
            
        ),
        width="100%",
    ),



####################
#edit_user_dialogo_component(player.persona_id,player.nombre,player.paterno,player.materno,player.ci,player.username,player.email,player.celular,player.tipo_u),
#persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str) -> rx.Component:
    
def card_song(persona_id:int,nombre:str,paterno:str,materno:str,ci:str,tipo_u:str) -> rx.Component:
  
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
        on_click=ReporteSeleccionEstudianteState.cambiar_nombre(*(persona_id,f'{LoginState.id_login}',nombre,paterno,materno,ci,tipo_u)),
  
    )


def card_seleccion_de_estudiante():
    #PagoEfectivoState.cagar_lista()
    return rx.card(
        rx.flex(
            rx.hstack(
                rx.text("Estudiante"),
                rx.input(
                    rx.input.slot(rx.icon("search")),
                    rx.input.slot(
                        rx.icon("x"),
                        justify="end",
                        cursor="pointer",
                        on_click=ReporteSeleccionEstudianteState.setvar("search_value", ""),
                        display=rx.cond(ReporteSeleccionEstudianteState.search_value, "flex", "none"),
                    ),
                    value=ReporteSeleccionEstudianteState.search_value,
                    placeholder="Buscar a Patrocinador...",
                    size="3",
                    max_width="250px",
                    width="100%",
                    variant="surface",
                    color_scheme="gray",
                    on_change=ReporteSeleccionEstudianteState.set_search_value,
                ),
            ),
            
            rx.scroll_area(
                rx.flex(
                    rx.foreach(
                        ReporteSeleccionEstudianteState.obtener_lista_estudiantes,
                        #ReporteSeleccionEstudianteState.getListaEstudiantes,
                        lambda x:card_song(persona_id=x.persona_id,nombre=x.nombre,paterno=x.paterno,materno=x.materno,ci=x.ci,tipo_u=x.tipo_u),
                    ),
                    direction="column",
                    spacing="1",
                ),
                scrollbars="vertical",
                width=["100%", "100%", "100%", "100%"],
                style={"height": 150},
                #height=["100%", "100%", "100%", "calc(100vh - 300px)"],
                type="scroll",
            ),
            
            direction="column",
            spacing="3",
        ),
        
        width="100%",
        #style={"maxWidth": 500},
    )
###############333


##############################################

def _items_selector(item: str, items_dict: dict) -> rx.Component:
    return rx.vstack(
        rx.flex(
            rx.hstack(
                rx.text(f"Se seleccionó ({(State.selected_items[item].length())}) Cursos"),
                _add_imput_buscar(),
                spacing="2",
                justify="end",
                width="100%",
                ),
            rx.hstack(
                
                _add_all_button(State.add_all_selected(item)),
                _clear_button(State.clear_selected(item)),
                _random_button(State.random_selected(item)),
                spacing="2",
                justify="end",
                width="100%",
            ),
            #direction="row",
            direction="column",
            spacing="2",
            align="center",
            width="100%",
        ),
        rx.flex(
            rx.foreach(
                State.selected_items[item],
                lambda team: _selected_item_badge(item, items_dict, team),
            ),
            wrap="wrap",
        ),
        rx.divider(),
        rx.flex(
            rx.foreach(
                items_dict, lambda team: _unselected_item_badge(item, items_dict, team)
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
                    on_click=State.setvar("search_value", ""),
                    display=rx.cond(State.search_value, "flex", "none"),
                ),
                value=State.search_value,
                placeholder="Buscar...",
                size="2",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=State.set_search_value,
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



def _get_item_color(
    item: str, items_dict: Dict[str, LiteralAccentColor]
) -> rx.Component:
    return rx.match(
        item, *[(t, items_dict.get(t, "blue")) for t in items_dict.keys()], "blue"
    )




badge_props = {
    "radius": "full",
    "variant": "surface",
    "size": "3",
    "margin": "5px",
    "cursor": "pointer",
    "style": {"_hover": {"opacity": 0.75}},
}


def _selected_item_badge(
    item_name: str, items_dict: Dict[str, LiteralAccentColor], item: str
) -> rx.Component:
    return rx.badge(
        rx.vstack(
            detallede_de_cursos_para_badge(item),
        ),
        # item, 
        rx.icon("x", size=18),
        color_scheme=_get_item_color(item, items_dict),
        **badge_props,
        on_click=lambda: State.remove_selected(item_name, item),
    )


def _unselected_item_badge(
    item_name: str, items_dict: Dict[str, LiteralAccentColor], items: List
) -> rx.Component:
    return rx.cond(
        State.selected_items[item_name].contains(items[0]),
        rx.box(),
        rx.badge(
            detallede_de_cursos_para_badge(items[0]),
            rx.icon("plus", size=18),
            color_scheme=_get_item_color(items[0], items_dict),
            **badge_props,
            on_click=lambda: State.add_selected(item_name, items[0]),
        ),
    )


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