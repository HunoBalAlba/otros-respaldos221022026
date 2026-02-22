import reflex as rx

from ..views.card_h_c_editar import mostrar_detalle_seleccion_usuario,seleccion_de_instructor
from ..views.card_h_c_quitar import quitar_cursos_del_docente
from ..backend.form_create_user_state import FormCreateUserState

from ..views.card_h_c_quitar import quitar_cursos_del_docente

#from ..backend.cargar_archivo_plano_state import ArchivoState

from typing import Union, List
from ..backend.backend import State

from ..backend.pago_efectivo_state import PagoEfectivoState
from ..model.song_model import SongModel


from ..backend.form_create_user_state import FormCreateUserState
from ..backend.form_edit_user_state import FormEditUserState
#FormEditUserState
#from ..views.card_inscribir_a_cursos import event_form
from ..backend.login_state import LoginState
#crear_usuario_form


from ..backend.form_create_paquete_state import FormCreatePaquteState



def contenedor_registro_paquete()->rx.Component:
    return rx.vstack(
        #opciones_despues_de_crear_usuario(),
        #seleccion_de_instructor(),
        #mostrar_detalle_seleccion_usuario(),
        #opciones_de_habilitar_cursos(),
        #designar_curso_a_docente(),
        formulario_paquete(),
        width="100%",
        direction="column",
        spacing="4",
        justify='center',
        align='center',
        color=rx.color_mode_cond(light="black", dark="white"),
    )



########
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
def form_select(
    label:  str, name: str
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            
                rx.select(
                    FormCreatePaquteState.values_niveles,
                    #SelectState3.values,
                    value=FormCreatePaquteState.value_nivel,
                    on_change=FormCreatePaquteState.set_value_nivel,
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


def formulario_paquete() -> rx.Component:
    return rx.box(
        rx.flex(
            rx.form.root(
                rx.flex(
                    
                    rx.flex(
                        form_field(
                            "Titulo del Paquete",
                            "",
                            #FormCreatePaquteState.nombre_archivo,
                            "text",
                            "titulo",
                            FormCreatePaquteState.set_titulo,
                        ),
                       
                        form_select(label="Nivel",name="nivel"),
                        
                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    cargar_archivo_plano_contenido(),
                    rx.cond(
                        FormCreatePaquteState.es_archivo_txt,
                        rx.vstack(
                            cargar_contenido_de_paquete(),
                        ),
                    ),
                    
                    
                    form_field(
                        "Description",
                        "Optional",
                        "text",
                        "descripcion",
                        FormCreatePaquteState.set_descripcion
                    ),
                    #direction="column",
                    #spacing="2",
                    cargar_archivos_imagen(),
                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                #cargar_archivos(),
                rx.flex(
                    mostrar_detalle_habilitacion_cursos(),
                    rx.form.submit(
                        rx.button("Registrar Nuevo Paquete",disabled=FormCreatePaquteState.validate_fields,
                                  on_click=FormCreatePaquteState.crear_nuevo_paquete(LoginState.id_login)),
                        as_child=True,

                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
                ),
                
                
                #on_submit=lambda form_data: rx.window_alert(  form_data.to_string()      ),
                #on_submit=FormCreatePaquteState.crear_nuevo_paquete(LoginState.id_login),
                #reset_on_submit=True,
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
                rx.data_list.label("Titulo"),
                rx.data_list.value(f"{(FormCreatePaquteState.titulo)}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nivel"),
                rx.data_list.value(f"{(FormCreatePaquteState.value_nivel)}"),
                align="center",
            ),rx.data_list.item(
                rx.data_list.label("Nombre de Archivo"),
                rx.data_list.value(f"{(FormCreatePaquteState.nombre_archivo)}"),
                align="center",
            ),
            #rx.divider(width="100%"),
            rx.data_list.item(
                rx.data_list.label("Descripcion"),
                rx.data_list.value(f" {(FormCreatePaquteState.descripcion)}"),
                align="center",
            ),rx.data_list.item(
                rx.data_list.label("Nombre de Archivo de logotipo"),
                rx.data_list.value(f"{(FormCreatePaquteState.nombre_archivo_img)}"),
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
                on_click=FormCreatePaquteState.handle_upload_txt(rx.upload_files(upload_id="upload1")),
            ),
            rx.button(
                "Borrar Archivo",
                on_click=rx.clear_selected_files("upload1"),
            ),
        ),
        rx.foreach(FormCreatePaquteState.archivos, lambda archivos: rx.image(src=rx.get_upload_url(archivos))),
        #padding="5em",
        padding="1em",
    )

def cargar_archivos_imagen()->rx.Component:

    return rx.vstack(
        rx.upload(
            rx.vstack(
                rx.button("Seleccionar Archivo de Imagen", color=color, bg="white", border=f"1px solid {color}",as_child=True),
                #rx.button("Seleccionar Archivo de Imagen", color=color, bg="white", border=f"1px solid {color}"),
                rx.text("Arrastre y suelte archivos aquí o haga clic para seleccionar archivos"),
            ),
            
            id="upload2",
            multiple=True,
            accept={
                "image/png": [".png"],
                "image/jpeg": [".jpg", ".jpeg"],
                "image/gif": [".gif"],
                "image/webp": [".webp"],
            },
            max_files=100,
            disabled=False,
            #on_keyboard=True,
            on_drop=FormCreatePaquteState.handle_upload_img(
                rx.upload_files(upload_id="upload2")
            ),
            border=f"1px dotted {color}",
            #padding="5em",
            padding="1em",
        ),
        rx.grid(
            rx.foreach(
                FormCreatePaquteState.img,
                lambda img: rx.vstack(
                    rx.image(src=rx.get_upload_url(img)),
                    rx.text(img),
                ),
            ),
            columns="2",
            spacing="1",
        ),
        #padding="5em",
        padding="1em",
    )

##################################


def cargar_contenido_de_paquete()->rx.Component:
    return rx.scroll_area(
    rx.flex(

        rx.list(
            rx.foreach(
                FormCreatePaquteState.lines_texto,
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


