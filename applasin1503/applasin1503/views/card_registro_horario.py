import reflex as rx

from typing import Union, List
from ..backend.backend import State

from ..backend.pago_efectivo_state import PagoEfectivoState
from ..model.song_model import SongModel

#from ..backend.data_items import teams_dict, position_dict, college_dict
from ..components.item_badges import _selected_item_badge, _unselected_item_badge

from ..backend.login_state import LoginState

from ..backend.form_create_horario_state import FormCreateHorarioState


def contenedor_registro_horario()->rx.Component:
    return rx.vstack(
        #opciones_despues_de_crear_usuario(),
        #seleccion_de_instructor(),
        #mostrar_detalle_seleccion_usuario(),
        #opciones_de_habilitar_cursos(),
        #designar_curso_a_docente(),
        formulario_horario(),
        width="100%",
        direction="column",
        spacing="4",
        justify='center',
        align='center',
        color=rx.color_mode_cond(light="black", dark="white"),
    )



####################
def detalle_de_recibo():
    return rx.card(
        titulo_del_recibo(),
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Status"),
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
#########

def titulo_del_recibo() -> rx.Component:
    return rx.box(
        rx.flex(
            rx.hstack(
                rx.badge(
                    #rx.icon(tag="calendar-plus", size=32),
                    rx.image(src="/logo_i.png", width="80px", height="auto"),
                    color_scheme="mint",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    
                        rx.heading(
                            "LABORATORIO SUPERIOR DE INFORMÁTICA",
                            size="3",
                            weight="bold",
                        ),
                    
                    
                        rx.heading(
                            "LASIN",
                            size="3",
                            weight="bold",
                        ),
                    
                        rx.heading(
                            "2024",
                            size="2",
                            weight="bold",
                        ),
                    
                    
                    
                    spacing="1",
                    height="100%",
                    #align_items="start",
                    align_items="center",
                ),
                
                height="100%",
                spacing="4",
                align_items="center",
                width="100%",
            ),
            
            width="100%",
            direction="column",
            spacing="4",
        ),
        size="3",
    )
################
def form_field(
    label: str, placeholder: str, type: str, name: str,on_change_funcion
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder, 
                    type=type,
                    on_change=on_change_funcion,
                    name=name,
                ),
                as_child=True,
            ),
            direction="column",
            spacing="1",
        ),
        #name=name,
        width="100%",
    )


def formulario_horario() -> rx.Component:
    return rx.box(
        rx.flex(
            rx.form.root(
                rx.flex(
                    
                    rx.flex(
                        form_field(
                            "Hora Inicio", "Hora Inicio", "time", "hora_inicio",FormCreateHorarioState.set_hora_inicio
                        ),
                        form_field(
                            "Hora Final", "Hora Final", "time", "hora_final",FormCreateHorarioState.set_hora_final
                        ),
                        
                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    #_items_selector("positions", position_dict),
                    select_dias_horario(label="Elija los días de la semana",lista=FormCreateHorarioState.values_dias,name="dias"
                                ,on_chage_function=FormCreateHorarioState.set_value_dia,valor_pordefecto=FormCreateHorarioState.value_dia),
                    

                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                #cargar_archivos(),
                rx.flex(
                    mostrar_detalle_habilitacion_cursos(),
                    rx.form.submit(
                        rx.button("Registrar Nuevo Horario"),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
                
                
                #on_submit=lambda form_data: rx.window_alert(form_data.to_string()),
                #reset_on_submit=False,

                on_submit=FormCreateHorarioState.crear_nuevo_horario,
                reset_on_submit=True,


            ),
            width="100%",
            direction="column",
            spacing="4",
            #width="100%",
            #direction="column",
            #spacing="4",
            justify='center',
            align='center',
                        
        ),
        size="3",
        width="100%",
    )
##########



def mostrar_detalle_habilitacion_cursos()->rx.Component:
    return rx.card(
        rx.data_list.root(
            
            rx.data_list.item(
                rx.data_list.label("Horario"),
                rx.data_list.value(f"{(FormCreateHorarioState.value_dia)}\n{(FormCreateHorarioState.hora_inicio)} - {(FormCreateHorarioState.hora_final)}"),
                #rx.data_list.value(f" ..................... "),
                align="center",
            ),
            
        ),
        width="100%",
    ),


################################
def text_nombre_campo(texto:str)->rx.Component:
    return rx.text(
                    texto,
                    #size="2",
                    mb="1",
                    #color_scheme="gray",
                ),

###############

"""
rx.hstack(
                rx.badge(
                    rx.icon(tag="calendar-plus", size=32),
                    color_scheme="mint",
                    radius="full",
                    padding="0.65rem",
                ),
                
                rx.vstack(
                    rx.heading(
                        "Create an event",
                        size="4",
                        weight="bold",
                    ),
                    rx.text(
                        "Fill the form to create a custom event",
                        size="2",
                    ),
                    spacing="1",
                    height="100%",
                    align_items="start",
                ),
                height="100%",
                spacing="4",
                align_items="center",
                width="100%",
            ),
"""


###############################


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


def _items_selector(item: str, items_dict: dict) -> rx.Component:
    return rx.vstack(
        rx.flex(
            rx.hstack(
                _add_all_button(State.add_all_selected(item)),
                _clear_button(State.clear_selected(item)),
                _random_button(State.random_selected(item)),
                spacing="2",
                justify="end",
                width="100%",
            ),
            direction="row",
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

##############

###############
def select_dias_horario(    label:  str, lista: List, name: str,on_chage_function,valor_pordefecto) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            
                rx.select(
                    lista,
                    #SelectState3.values,
                    
                    value=valor_pordefecto,
                    default_value=valor_pordefecto,
                    on_change=on_chage_function,
                    name=name,
                ),
               
            #direction="column",
            #spacing="1",

            direction="column",
            spacing="1",
            align="stretch"
        ),
        #name=name,
        #width="100%",
        #name=name,
        #width="30vw",   #############
        width="100%",
    )
