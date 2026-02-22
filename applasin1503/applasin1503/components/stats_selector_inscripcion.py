import reflex as rx
from ..backend.backend import State
from ..backend.data_items import teams_dict, position_dict, college_dict
from .item_badges import _selected_item_badge, _unselected_item_badge

from ..views.card_agregar_usuario import crear_usuario_form
from ..backend.form_create_user_state import FormCreateUserState

from ..views.card_cobrar_dinero import contenedor_pagos,detalle_de_recibo
from ..views.card_inscripcion_cursos import contenedor_Cursos

from ..views.card_habilitar_cursos import contenedor_habilitar_cursos 
#from ..views.cardrRegistro_h_c_p_l import contenedor_registro_horaio_curso_paquete_lab

from ..views.card_registro_paquete import contenedor_registro_paquete
from ..views.card_registro_horario import contenedor_registro_horario
from ..views.card_registro_costo import contenedor_registro_costo_cde_cursos
from ..views.card_registro_laboratorio import contenedor_registro_Laboratorio

from ..backend.inscripcion_cursos_state import IncripcionCursosState
from ..backend.cobrar_dinero_state import CobrarDineroState
from ..backend.habilitar_cursos_state import HabilitarCursoState
from .. import styles

from ..views.table_horario_editar import main_table_horario,card_uno_horario,card_dos_horario,mostrar_horas_seleccionados
#from ..views.tabla_horario_dos import BasicChipsState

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


def _items_selector(item: str, items_dict: dict) -> rx.Component:
    return rx.vstack(
        rx.flex(
            rx.hstack(
                rx.text(f"{item}   ({(State.selected_items[item].length())})"),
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


def _accordion_header_stat(icon: str, text: str, item: str) -> rx.Component:
    return rx.hstack(
        rx.badge(
                    rx.icon(tag=icon, size=24),
                    color_scheme="lime",
                    radius="full",
                    #padding="0.65rem",
                ),
        #rx.icon(icon, size=24),
        rx.heading(text + f" ({(State.selected_items[item].length())})", size="5"),
        spacing="2",
        align="center",
        width="100%",
    )


def _accordion_header(icon: str, text: str) -> rx.Component:
    return rx.hstack(
        rx.badge(
                    rx.icon(tag=icon, size=24),
                    color_scheme="blue",
                    radius="full",
                    #padding="0.65rem",
                ),
        #rx.icon(icon, size=24),
        rx.heading(text, size="5"),
        spacing="2",
        align="center",
        width="100%",
    )
def _accordion_header_otor_color(icon: str, text: str) -> rx.Component:
    return rx.hstack(
        rx.badge(
                    rx.icon(tag=icon, size=24),
                    color_scheme="green",
                    radius="full",
                    #padding="0.65rem",
                ),
        #rx.icon(icon, size=24),
        rx.heading(text, size="5"),
        spacing="2",
        align="center",
        width="100%",
    )

def _age_selector() -> rx.Component:
    return rx.vstack(
        rx.slider(
            default_value=[19, 40],
            min=19,
            variant="soft",
            max=40,
            on_change=State.set_age,
        ),
        rx.hstack(
            rx.badge("Min Age: ", State.age[0]),
            rx.spacer(),
            rx.badge("Max Age: ", State.age[1]),
            width="100%",
        ),
        width="100%",
    )


def _salary_selector() -> rx.Component:
    return rx.vstack(
        rx.slider(
            default_value=[0, 25000000],
            min=0,
            variant="soft",
            max=25000000,
            on_value_commit=State.set_salary,
        ),
        rx.hstack(
            rx.badge("Min Salary: ", State.salary[0]),
            rx.spacer(),
            rx.badge("Max Salary: ", State.salary[1]),
            width="100%",
        ),
        width="100%",
    )


def stats_selector() -> rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=_accordion_header_stat("user-plus", "Agregar Usuarios", "teams"),
            #content=_items_selector("teams", teams_dict),
            content=rx.vstack(
                        crear_usuario_form(),

                        
                        #rx.text("crear_usuario_form"),
                        #notificacion_despues_de_cada_accion(),
                        #opciones_despues_de_crear_usuario(),
                        # spacing="2",
                        # direction="column",
                    ),
            value="teams",
        ),
        rx.accordion.item(
            header=_accordion_header_stat("graduation-cap", "Inscribir a Cursos", "colleges"),
            content=rx.vstack(
                contenedor_Cursos(),
            ),
            value="colleges",
            #on_click=IncripcionCursosState.cargar_estudiantes_a_la_lista_22,
        ),
        rx.accordion.item(
            header=_accordion_header_stat("dollar-sign", "Cobrar Dinero", "positions"),
            content=rx.vstack(
                contenedor_pagos(),
                
            ),
            value="positions",
            #on_click=CobrarDineroState.cargar_estudiantes_a_la_lista, ###########
        ),
        rx.accordion.item(
            header=_accordion_header_otor_color("person-standing", "Habilitar Cursos"),
            
            content=rx.vstack(
                contenedor_habilitar_cursos(),
            ),
            value="salary",
            #on_click=HabilitarCursoState.preparar_habilitar_cursos,
        ),
        # rx.accordion.item(
        #     header=_accordion_header_otor_color("person-standing", "Designar Horario"),
        #     content=rx.text("hola"),
        #     #rx.scroll_area(
        #         # rx.flex(
        #         #     card_uno_horario(),
        #         #     mostrar_horas_seleccionados(),   
        #         #     spacing="2",
        #         #     direction="column",
        #         #     #width="100%",
        #         # ),
        #         #rx.box(
        #                 #main_table_horario(),
        #         #),        
        #         # rx.flex(
        #         #     card_dos_horario(),
                    
        #         #     # spacing="2",
        #         #     # direction="column",
        #         #     spacing="2",
        #         #     direction="column",
        #         #     #width="100%",
        #         # ),
        #         #     type="always",
        #         # scrollbars="both",
        #     #style={"height": "50vh","width": "100vh"},

        #     #),
        #     value="horario_d",
        #     #on_click=HabilitarCursoState.preparar_habilitar_cursos,
        # ),
        rx.accordion.item(
            header=_accordion_header("user", "Registrar Paquete"),
            content=rx.vstack(
                contenedor_registro_paquete(),
                #contenedor_registro_horaio_curso_paquete_lab(),
            ),
            value="paquete",
            
        ),
        # rx.accordion.item(
        #     header=_accordion_header("user", "Registrar Horario"),
        #     content=rx.vstack(
        #         contenedor_registro_horario(),
        #         #contenedor_registro_horaio_curso_paquete_lab(),
        #     ),
        #     value="horario",
        # ),
        rx.accordion.item(
            header=_accordion_header("user", "Registrar Costo"),
            content=rx.vstack(
                #contenedor_registro_horaio_curso_paquete_lab(),
                #rx.text("costos"),
                contenedor_registro_costo_cde_cursos(),
            ),
            value="costo",
        ),
        rx.accordion.item(
            header=_accordion_header("user", "Registrar Laboratorio"),
            content=rx.vstack(
                #rx.text("Laboratorios"),
                contenedor_registro_Laboratorio(),
                #contenedor_registro_horaio_curso_paquete_lab(),
            ),
            value="laboratorio",
        ),
        collapsible=True,
        default_value="teams",
        type="single",
        #variant="outline",
        variant="ghost",
        width="100%",
        ###
        size="3",
        #width="100%",
        #box_shadow=styles.box_shadow_style,
        
    )
#######################


########################################
def lista_usuarios_a_pagar()->rx.Component:
    return rx.vstack(
        rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=State.setvar("search_value", ""),
                    display=rx.cond(State.search_value, "flex", "none"),
                ),
                value=State.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=State.set_search_value,
            ),
            rx.select(
                ["Apple", "Orange", "Banana", "Grape", "Pear"],
                color="pink",
                variant="soft",
                radius="full",
                width="100%",
                default_value="apple",
            ),
            align="center",
            justify="end",
            spacing="3",
            wrap="wrap",
            width="100%",
            padding_bottom="1em",
    ),

#############################  call out e incribir a un curso
def opciones_despues_de_crear_usuario()->rx.Component:
    return rx.cond(
        ~(FormCreateUserState.error_save_user),###############33  revisar
        rx.flex(
                                    
            detalle_reguistro_usuario(),
            rx.button(
                "Editar Usuario"
            ),          
            spacing="2",
            direction="column",
                
        ),
                   
    ),


def detalle_reguistro_usuario()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        f"{FormCreateUserState.list_p_u_creado[0].tipo_u}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("CI"),
                rx.data_list.value(f"{FormCreateUserState.ci_save}"),
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre"),
                rx.data_list.value(f"{FormCreateUserState.list_p_u_creado[0].nombre.upper()} {FormCreateUserState.list_p_u_creado[0].paterno.upper()} {FormCreateUserState.list_p_u_creado[0].materno.upper()}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Email"),
                rx.data_list.value(
                    rx.link(
                        f"{FormCreateUserState.list_p_u_creado[0].email}",
                        href="mailto:success@reflex.dev",
                    ),
                ),
            ),
            rx.data_list.item(
                rx.data_list.label("Telefono Celular"),
                rx.data_list.value(
                    rx.link(
                        f"{FormCreateUserState.list_p_u_creado[0].celular}",
                        href="https://reflex.dev",
                    ),
                ),
            ),
        ),
        width="100%",
    ),

##########
def notificacion_despues_de_cada_accion()->rx.Component:
    return  rx.cond(
                            ~(FormCreateUserState.error_save_user),###############33  revisar
                                    rx.callout(
                                        f"Se ha guardardado al Usuario con C.I.: {FormCreateUserState.ci_save} *******",
                                        icon="info",
                                        color_scheme="blue",
                                        role="alert",
                                        #style={"margin_top": "10px"}
                                    ),
                             
                        ),

                    ##############################3