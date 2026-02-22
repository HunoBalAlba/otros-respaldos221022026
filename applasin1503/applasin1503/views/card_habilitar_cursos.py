import reflex as rx

from ..views.card_h_c_editar import mostrar_detalle_seleccion_usuario,seleccion_de_instructor
from ..views.card_h_c_quitar import quitar_cursos_del_docente
from ..backend.form_create_user_state import FormCreateUserState

from ..views.card_h_c_quitar import quitar_cursos_del_docente

from ..backend.habilitar_cursos_state import HabilitarCursoState

from typing import Union, List
from ..backend.backend import State

#from ..backend.pago_efectivo_state import PagoEfectivoState
from ..model.song_model import SongModel


from ..backend.form_create_user_state import FormCreateUserState
from ..backend.form_edit_user_state import FormEditUserState
#FormEditUserState
#from ..views.card_inscribir_a_cursos import event_form
from ..backend.login_state import LoginState
#crear_usuario_form

#from ..views.tabla_horario_dos import agregar_cursos_a_horario,boton_guardar_asignacion_horario,seleccionar_laboratorio,seleccionar_paquete_instructor




def contenedor_habilitar_cursos()->rx.Component:
    return rx.vstack(
        #opciones_despues_de_crear_usuario(),
        #####seleccion_de_instructor(),

        card_seleccion_de_docenteee(),
        #mostrar_detalle_seleccion_docente(),
        #opciones_de_habilitar_cursos(),
        designar_curso_a_docente(),

        width="100%",
        direction="column",
        spacing="4",
        justify='center',
        align='center',
        color=rx.color_mode_cond(light="black", dark="white"),
    )


def mostrar_detalle_seleccion_docente()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        HabilitarCursoState.tipo_u,
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            
            rx.data_list.item(
                rx.data_list.label("C.I."),
                rx.data_list.value(f"{(HabilitarCursoState.ci)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre:"),
                rx.data_list.value(f"{(HabilitarCursoState.nombre_completo)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Cursos:"),
                rx.data_list.value(f"{(HabilitarCursoState.cursos_actuales_del_docente)}"),
                align="center",
            ),
            
            
        ),
        width="100%",
    ),

    
def card_song(docente_id:int,nombre:str,paterno:str,materno:str,ci:str,tipo_u:str) -> rx.Component:
  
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
        on_click=HabilitarCursoState.cambiar_nombre(*(docente_id,f'{LoginState.id_login}',nombre,paterno,materno,ci,tipo_u)),
  
    )


def card_seleccion_de_docenteee():
    return rx.card(
        rx.flex(
            rx.popover.root(
                rx.popover.trigger(
                    rx.button(
                        rx.icon("plus", size=16),
                        "Seleccionar Instructor",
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
                        rx.text("Instructor"),
                        rx.input(
                            rx.input.slot(rx.icon("search")),
                            rx.input.slot(
                                rx.icon("x"),
                                justify="end",
                                cursor="pointer",
                                on_click=HabilitarCursoState.setvar("search_value", ""),
                                display=rx.cond(HabilitarCursoState.search_value, "flex", "none"),
                            ),
                            value=HabilitarCursoState.search_value,
                            placeholder="Buscar a Estudiante...",
                            size="3",
                            max_width="250px",
                            width="100%",
                            variant="surface",
                            color_scheme="gray",
                            on_change=HabilitarCursoState.set_search_value,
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
                                        HabilitarCursoState.filtered_sorted_items,
                                        #IncripcionCursosState.obtener_lista_estudiantes,
                                        #IncripcionCursosState.getListaEstudiantes,
                                        lambda x:rx.popover.close(card_song(docente_id=x.id_instructor,nombre=x.nombre,paterno=x.paterno,materno=x.materno,ci=x.ci,tipo_u=x.tipo_u),),                                    ),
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
                        HabilitarCursoState.instructor_selecionado,
                        rx.box(
                            mostrar_detalle_seleccion_docente(),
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

#############
def opciones_de_habilitar_cursos()->rx.Component:
    return rx.vstack(
        
        rx.tabs.root(
            rx.tabs.list(
                _tabs_trigger("Designar", value="table"),
                _tabs_trigger("Editar",  value="editar"),
                _tabs_trigger("Quitar",  value="quitar"),
            ),
            rx.tabs.content(
                #acordion_inscripcion_usuario(),
                #main_table(),
                rx.vstack(
                    #card_pago_efectivo(),
                    #mostrar_detalle_seleccion_usuario(),
                    #formulario_pago_efectivo(),
                    #rx.text("Designar"),
                    designar_curso_a_docente(),
                    spacing="2",
                ),
                
                margin_top="1em",
                value="table",
            ),
            
            rx.tabs.content(
                designar_curso_a_docente(),
                #rx.text("Editar"),
                margin_top="1em",
                value="editar",
            ),

            rx.tabs.content(
                quitar_cursos_del_docente(),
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

def _accordion_header(icon: str, text: str) -> rx.Component:
    return rx.hstack(
        rx.icon(icon, size=24),
        rx.heading(text, size="5"),
        spacing="2",
        align="center",
        width="100%",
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
    label: str, placeholder: str, type: str, name: str,on_chage_function,valuee:str
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder, 
                    type=type,
                    #value=valuee,
                    on_change=on_chage_function
                ),
                as_child=True,
            ),
            direction="column",
            spacing="1",
        ),
        name=name,
        width="100%",
    )
def form_select(
    label:  str, lista: List, name: str,on_chage_function,valor:str
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            
                rx.select(
                    lista,
                    #SelectState3.values,
                    value=valor,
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


def designar_curso_a_docente() -> rx.Component:
    return rx.box(
        rx.flex(
            rx.form.root(
                rx.flex(
                    rx.flex(
                        form_select(label="Paralelo",name="paralelo",lista=HabilitarCursoState.lista_paralelos_disponibles,on_chage_function=HabilitarCursoState.set_paralelo_value,valor=HabilitarCursoState.paralelo_value),
                        
                        direction="column",
                    ),
                    rx.flex(
                        form_select(label="Paquete",name="paquete",lista=HabilitarCursoState.lista_paquetes_str,on_chage_function=HabilitarCursoState.set_paquete_value,valor=HabilitarCursoState.paquete_value),
                        
                        direction="column",
                    ),
                    #seleccionar_paquete(),
                    rx.flex(
                        form_field(
                            "Fecha de Inicio", "2024-11-08", "date", "event_date",HabilitarCursoState.set_fecha_inicio_curso,HabilitarCursoState.fecha_inicio_curso),
                       
                        form_select(label="Duración",name="duracion",lista=HabilitarCursoState.duracion_list,on_chage_function=HabilitarCursoState.set_duracion_value,valor=HabilitarCursoState.duracion_value),
                        
                        
                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    
                    # rx.flex(
                        
                    #         #boton_guardar_asignacion_horario(),
                    #        #rx.text("agregar horario"), 
                        
                    #     # seleccionar_laboratorio(),
                    #     # seleccionar_paquete_instructor(),
                    #     # rx.card(
                    #     #     agregar_cursos_a_horario(),
                    #     #     width="100%",
                    #     # ),
                    #     #agregar_cursos_a_horario(),

                    #     # direction="column",
                    #     # spacing="2",
                    #     # width="100%",

                    #         # spacing="2",
                    #         # direction="column",
                    #         # justify = "start",
                    #         # align="start",

                    #         form_select(label="Horario",name="horario",lista=HabilitarCursoState.lista_horario_str,on_chage_function=HabilitarCursoState.set_horario_value,valor=HabilitarCursoState.horario_value),
                        
                    #         form_select(label="Laboratorio",name="laboratorio",lista=HabilitarCursoState.lista_laboratorios_str,on_chage_function=HabilitarCursoState.set_laboratorio_value,valor=HabilitarCursoState.laboratorio_value),
                        
                    #     # #spacing="3",
                    #     # #flex_direction="row",

                    #     spacing="3",
                    #     flex_direction=[
                    #         "column",
                    #         "row",
                    #         "row",
                    #     ],
                    # ),
                    
                    rx.flex(
                        form_select(label="Costo",name="costo",lista=HabilitarCursoState.lista_costo_str,on_chage_function=HabilitarCursoState.set_costo_value,valor=HabilitarCursoState.costo_value),
                        form_select(label="Modalidad",name="modalidad",lista=HabilitarCursoState.modalidad_list,on_chage_function=HabilitarCursoState.set_modalidad_value,valor=HabilitarCursoState.modalidad_value),
                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    
                    
                    form_field(
                        "Descripción",
                        "Opcional",
                        "text",
                        "descripción",
                        HabilitarCursoState.set_descripcion,
                        HabilitarCursoState.descripcion
                    ),
                    #direction="column",
                    #spacing="2",

                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                rx.flex(
                    mostrar_detalle_habilitacion_cursos(),
                    rx.form.submit(
                        rx.button(
                            "habilitar Curso",
                            disabled=HabilitarCursoState.validar_campos_entrada,
                            ),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
                
                
                #on_submit=lambda form_data: rx.window_alert(      form_data.to_string()     ),
                #reset_on_submit=False,
                on_submit=HabilitarCursoState.create_new_curso_del_mes(LoginState.id_login),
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
def seleccionar_paquete()->rx.Component:
    return rx.select(
        ["Apple", "Orange", "Banana", "Grape", "Pear"],
        #color="pink",
        variant="soft",
        radius="full",
        width="100%",
        default_value="Apple",
    )


def mostrar_detalle_habilitacion_cursos()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Inicio del Curso"),
                rx.data_list.value(
                    rx.badge(
                        f"{HabilitarCursoState.fecha_inicio_curso}  -  {HabilitarCursoState.duracion_value}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
                    ######################
                #instructor_id:int
                #paquete_id:int    
                #fecha_inicio:str=""
                #duracion:str
                #horario_id:int

                #laboratorio_id:int
                #costo_id:int
                #modalidad:str
                #descripcion:str
                    #################
            rx.data_list.item(
                rx.data_list.label("Instructor"),
                rx.data_list.value(rx.code(f"{HabilitarCursoState.nombre_completo}")),
            ),
            rx.data_list.item(
                rx.data_list.label("Paquete"),
                rx.data_list.value(f"{(HabilitarCursoState.paquete_value)}"),
                align="center",
            ),
            # rx.data_list.item(
            #     rx.data_list.label("Horario"),
            #     rx.data_list.value(f"{(HabilitarCursoState.horario_value)}"),
            #     align="center",
            # ),
            
            rx.divider(width="100%"),
            rx.data_list.item(
                rx.data_list.label("Costo"),
                rx.data_list.value(f"{(HabilitarCursoState.costo_value)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Modalida"),
                rx.data_list.value(f"{(HabilitarCursoState.modalidad_value)}"),
                align="center",
            ),
            # rx.data_list.item(
            #     rx.data_list.label("Laboratorio"),
            #     rx.data_list.value(f"{(HabilitarCursoState.laboratorio_value)}"),
            #     align="center",
            # ),
            rx.data_list.item(
                rx.data_list.label("Descripción"),
                rx.data_list.value(f"{(HabilitarCursoState.descripcion)}"),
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