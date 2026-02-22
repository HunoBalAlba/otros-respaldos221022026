import reflex as rx


from ..backend.cargar_archivo_plano_state import ArchivoState
from typing import Union, List
#from ..views.card_inscribir_a_cursos import event_form
from ..backend.login_state import LoginState
#crear_usuario_form

from ..backend.form_create_costo_state import FormCreateCostoState




def contenedor_registro_costo_cde_cursos()->rx.Component:
    return rx.vstack(
        #opciones_despues_de_crear_usuario(),
        #seleccion_de_instructor(),
        #mostrar_detalle_seleccion_usuario(),
        #opciones_de_habilitar_cursos(),
        #designar_curso_a_docente(),
        formulario_costo(),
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
def form_select(
    label:  str, name: str) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            
                rx.select(
                    #lista,
                    FormCreateCostoState.values_monedas,
                    value=FormCreateCostoState.value_moneda,
                    #default_value=FormCreateCostoState.value_moneda,
                    on_change=FormCreateCostoState.set_value_moneda,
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
        #name=name,
        width="100%",
    )


def formulario_costo() -> rx.Component:
    return rx.box(
        rx.flex(
            rx.form.root(
                rx.flex(
                    rx.flex(
                        form_field(
                            "Monto",
                            "Monto",
                            "tel",
                            "monto",
                            FormCreateCostoState.set_monto,
                        ),
                       
                        #form_select(label="Moneda",name="moneda",lista=FormCreateCostoState.lista_costos,on_chage_function=FormCreateCostoState.set_moneda),
                        form_select(label="Moneda",name="moneda"),
                        
                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                            
                        ],
                    ),
                    
                    form_field(
                        "Descripción",
                        "Optional",
                        "text",
                        "descripcion",
                        FormCreateCostoState.set_descripcion,
                    ),
                    #direction="column",
                    #spacing="2",

                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                #cargar_archivos(),
                rx.flex(
                    mostrar_detalle_habilitacion_costo(),
                    rx.form.submit(
                        rx.button(
                            "Registrar Nuevo Costo",
                            
                        ),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
                
                #crear_nuevo_Costo
                #on_submit=lambda form_data: rx.window_alert(     form_data.to_string()      ),
                on_submit=FormCreateCostoState.crear_nuevo_Costo,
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


def mostrar_detalle_habilitacion_costo()->rx.Component:
    return rx.card(
        rx.data_list.root(
            
            rx.data_list.item(
                rx.data_list.label("Monto"),
                rx.data_list.value(f"{FormCreateCostoState.value_moneda} {(FormCreateCostoState.monto)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Descripción"),
                rx.data_list.value(f"{(FormCreateCostoState.descripcion)}"),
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
def cargar_archivo_plano_contenido()->rx.Component:

    return rx.vstack(
        rx.upload(
            rx.vstack(
                rx.button("Seleccionar Archivo", color=color, bg="white", border=f"1px solid {color}"),
                rx.text("Arrastre y suelte archivos aquí o haga clic para seleccionar archivos"),
            ),
            id="upload1",
            border=f"1px dotted {color}",
            #padding="5em",
            padding="1em",
            width="100%",
        ),
        rx.hstack(rx.foreach(rx.selected_files("upload1"), rx.text)),
        
        rx.hstack(
            rx.button(
                "Subir Archivo",
                on_click=ArchivoState.handle_upload(rx.upload_files(upload_id="upload1")),
            ),
            rx.button(
                "Borrar Archivo",
                on_click=rx.clear_selected_files("upload1"),
            ),
        ),
        rx.foreach(ArchivoState.img, lambda img: rx.image(src=rx.get_upload_url(img))),
        #padding="5em",
        padding="1em",
    )

def cargar_archivos_2222222222()->rx.Component:

    return rx.vstack(
        rx.upload(
            rx.vstack(
                rx.button("Seleccionar Archivo", color=color, bg="white", border=f"1px solid {color}",as_child=True),
                rx.text("Arrastre y suelte archivos aquí o haga clic para seleccionar archivos"),
            ),
            id="upload2",
            multiple=True,
            accept = {
                
                "text/txt": [".txt"],
                "text/md": [".md"],
                
            },
            max_files=5,
            disabled=False,
            #on_keyboard=True,
            on_drop=ArchivoState.handle_upload(rx.upload_files(upload_id="upload2")),
            border=f"1px dotted {color}",
            padding="5em",
        ),
        rx.grid(
            rx.foreach(
                ArchivoState.img,
                lambda img: rx.vstack(
                    rx.image(src=rx.get_upload_url(img)),
                    rx.text(img),
                ),
            ),
            columns="2",
            spacing="1",
        ),
        padding="5em",
    )


##################################


def cargar_contenido_de_paquete()->rx.Component:
    return rx.scroll_area(
    rx.flex(

        rx.list(
            rx.foreach(
                ArchivoState.lines_texto,
                lambda item: colored_box_index( item ),
            ),
            #rx.list.item("Example 1"),
            #rx.list.item("Example 2"),
            #rx.list.item("Example 3"),
        ),
        padding="8px",
            spacing="4",
            style={"width": 400},
    ),
    type="always",
    scrollbars="both",
    style={"height": 300},
)

def colored_box_index( item: str):
    return rx.box(rx.text(item))


