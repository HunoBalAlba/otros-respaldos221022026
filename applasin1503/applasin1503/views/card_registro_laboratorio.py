import reflex as rx

from typing import Union, List

from ..backend.form_create_user_state import FormCreateUserState
from ..backend.form_edit_user_state import FormEditUserState
#FormEditUserState
#from ..views.card_inscribir_a_cursos import event_form
from ..backend.login_state import LoginState
#crear_usuario_form


from ..backend.form_create_laboratorio_state import FormCreateLaboratorioState



def contenedor_registro_Laboratorio()->rx.Component:
    return rx.vstack(
        #opciones_despues_de_crear_usuario(),
        #seleccion_de_instructor(),
        #mostrar_detalle_seleccion_usuario(),
        #opciones_de_habilitar_cursos(),
        #designar_curso_a_docente(),
        formulario_laboratorio(),
        width="100%",
        direction="column",
        spacing="4",
        justify='center',
        align='center',
        color=rx.color_mode_cond(light="black", dark="white"),
    )



################
def form_field(
    label: str, placeholder: str, type: str, name: str,funcion_cambio
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    type=type,
                    on_change=funcion_cambio,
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

def formulario_laboratorio() -> rx.Component:
    return rx.box(
        rx.flex(
            rx.form.root(
                rx.flex(
                    
                    rx.flex(
                        form_field(
                            "Nombre",
                            "Optional",
                            "text",
                            "nombre",
                            FormCreateLaboratorioState.set_nombre,
                        ),
                       
                        form_field(
                            "Cupo",
                            "Optional",
                            "tel",
                            "cupo",
                            FormCreateLaboratorioState.set_cupo,
                        ),
                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    rx.flex(
                        form_field(
                            "Ubicacion GPS",
                            "Optional",
                            "text",
                            "ubicacion_gps",
                            FormCreateLaboratorioState.set_ubicacion_gps,
                        ),
                       
                        form_field(
                            "Dirección",
                            "Optional",
                            "text",
                            "direccion",
                            FormCreateLaboratorioState.set_direccion,
                        ),
                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    
                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                #cargar_archivos(),
                rx.flex(
                    mostrar_detalle_registro_de_laboratorio(),
                    rx.form.submit(
                        rx.button("Registrar Nuevo Laboratorio"),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
                                
                #on_submit=lambda form_data: rx.window_alert(  form_data.to_string()   ),
                #reset_on_submit=True,

                on_submit=FormCreateLaboratorioState.crear_nuevo_laboratorio,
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


def mostrar_detalle_registro_de_laboratorio()->rx.Component:
    return rx.card(
        rx.data_list.root(
            
            rx.data_list.item(
                rx.data_list.label("Nombre"),
                rx.data_list.value(f"{(FormCreateLaboratorioState.nombre)}"),
            ),
            rx.data_list.item(
                rx.data_list.label("Cupo"),
                rx.data_list.value(f"{(FormCreateLaboratorioState.cupo)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Ubicación GPS"),
                rx.data_list.value(f"{(FormCreateLaboratorioState.ubicacion_gps)}"),
                align="center",
            ),
            
            #rx.divider(width="100%"),
            rx.data_list.item(
                rx.data_list.label("Dirección"),
                rx.data_list.value(f" {(FormCreateLaboratorioState.direccion)}"),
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
color = "rgb(107,99,246)"

##################################
