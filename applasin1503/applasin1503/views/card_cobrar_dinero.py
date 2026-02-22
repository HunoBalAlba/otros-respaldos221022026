import reflex as rx

from ..views.card_pago_efectivo import formulario_pago_efectivo#,seleccion_de_estudiante
from ..views.card_pago_electronico import buscar_deposito
from ..backend.form_create_user_state import FormCreateUserState

from ..backend.cobrar_dinero_state import CobrarDineroState
from ..backend.login_state import LoginState
from ..backend.pago_efectivo_state import PagoEfectivoState

from ..backend.backend import State


def contenedor_pagos()->rx.Component:
    return rx.flex(
        #opciones_despues_de_crear_usuario(),
        card_seleccion_de_estudiante(),
        #rx.cond(
         #       CobrarDineroState.search_value!="",
                #mostrar_detalle_estudiante(),
        #),
        #mostrar_detalle_seleccion_usuario(),
        opciones_de_pago(),

        mostrar_detalle_seleccion_usuario(),
        
        detalle_de_recibo(),
        notificacion_despues_de_cada_accion(),
        rx.flex(
            rx.cond(
                True,
                rx.flex(
                    
                    rx.form.submit(
                        rx.button("Generar Recibo"),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
            ),
            
            spacing="2",
            direction="column",
            #width="100%",
            #direction="column",
            #spacing="2",
            ##justify='center',
            #align='center',
        ),
        spacing="2",
        direction="column",
        width="100%",
        #direction="column",
        #spacing="2",
        #justify='center',
        #align='center',
        color=rx.color_mode_cond(light="black", dark="white"),

    )


#############
def opciones_de_pago()->rx.Component:
    return rx.vstack(
        
        rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger("Efecivo", "dollar-sign", value="table"),
                _tabs_trigger("Electronico", "shield-half", value="stats"),
            ),
            rx.tabs.content(
                #acordion_inscripcion_usuario(),
                #main_table(),
                rx.vstack(
                    #card_pago_efectivo(),
                    #mostrar_detalle_seleccion_usuario(),
                    formulario_pago_efectivo(),
                    spacing="2",
                ),
                
                margin_top="1em",
                value="table",
            ),
            
            rx.tabs.content(
                buscar_deposito(),
                margin_top="1em",
                value="stats",
            ),
            default_value="table",
            width="100%",
        ),
        width="100%",
        #spacing="6",
        #padding_x=["1.5em", "1.5em", "3em", "5em"],
        #padding_y=["1.25em", "1.25em", "2em"],
    )


def _tabs_trigger(text: str, icon: str, value: str):
    return rx.tabs.trigger(
        rx.hstack(
            #rx.icon(icon, size=24),
            rx.icon(icon, size=20),
            #rx.heading(text, size="5"),
            rx.heading(text, size="4"),
            #spacing="2",
            spacing="1",
            align="center",
            width="100%",
        ),
        value=value,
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
        width="100%",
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
                    #padding="0.65rem",
                    padding="0.10rem"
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
                                        width="100%",
                                    ),
                             
                        ),

                    ##############################3


                      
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
        on_click=CobrarDineroState.cambiar_nombre(*(persona_id,f'{LoginState.id_login}',nombre,paterno,materno,ci,tipo_u)),
  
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
                        on_click=CobrarDineroState.setvar("search_value", ""),
                        display=rx.cond(CobrarDineroState.search_value, "flex", "none"),
                    ),
                    value=CobrarDineroState.search_value,
                    placeholder="Buscar a Estudiante...",
                    size="3",
                    max_width="250px",
                    width="100%",
                    variant="surface",
                    color_scheme="gray",
                    on_change=CobrarDineroState.set_search_value,
                ),
            ),
            

            rx.cond(
                #CobrarDineroState.search_value!="",
                True,
                rx.vstack(
                
                    rx.scroll_area(
                        rx.flex(
                            rx.foreach(
                                CobrarDineroState.filtered_sorted_items,
                                #CobrarDineroState.obtener_lista_estudiantes,
                                #CobrarDineroState.getListaEstudiantes,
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
                    mostrar_detalle_estudiante(),
                ),
            ),
            
            
            direction="column",
            spacing="3",
        ),
        
        width="100%",
        #style={"maxWidth": 500},
    )


##########################
def mostrar_detalle_estudiante()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        CobrarDineroState.tipo_u,
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            
            rx.data_list.item(
                rx.data_list.label("C.I."),
                rx.data_list.value(f"{(CobrarDineroState.ci)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre:"),
                rx.data_list.value(f"{(CobrarDineroState.nombre_completo)}"),
                align="center",
            ),
            
            
        ),
        width="100%",
    ),


def mostrar_detalle_seleccion_usuario()->rx.Component:
    return rx.card(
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
                rx.data_list.label("CI"),
                rx.data_list.value(f"mmm  {(PagoEfectivoState.ci)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Name"),
                rx.data_list.value(f"mmm  {(PagoEfectivoState.nombre)}"),
                align="center",
            ),
            
            rx.divider(width="100%"),
            rx.data_list.item(
                rx.data_list.label("Cursos"),
                rx.data_list.value(f" ({(State.selected_items["positions"])})"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Monto a Pagar"),
                rx.data_list.value(f" {(State.selected_items["positions"].length()*230)}"),
                align="center",
            ),
            rx.divider(width="100%"),
            rx.data_list.item(
                rx.data_list.label("Monto"),
                rx.data_list.value(f"{(PagoEfectivoState.monto)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Saldo"),
                rx.cond(
                    (State.selected_items["positions"].length()*230)-(PagoEfectivoState.monto)<0,
                    rx.data_list.value("0"),
                ),
                rx.cond(
                    (State.selected_items["positions"].length()*230)-(PagoEfectivoState.monto)>0,
                    rx.data_list.value(f"  {(State.selected_items["positions"].length()*230)-(PagoEfectivoState.monto)}"),
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("A Cuenta"),
                rx.cond(
                    (PagoEfectivoState.monto)-(State.selected_items["positions"].length()*230)<0,
                    rx.data_list.value("0"),
                ),
                rx.cond(
                    (PagoEfectivoState.monto)-(State.selected_items["positions"].length()*230)>0,
                    rx.data_list.value(f" {(PagoEfectivoState.monto)-(State.selected_items["positions"].length()*230)}"),
                ),
                
                align="center",
            ),
        ),
        width="100%",
    ),

