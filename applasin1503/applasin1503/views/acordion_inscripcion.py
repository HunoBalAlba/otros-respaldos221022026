import reflex as rx
from ..backend.backend import State
from ..views.card_agregar_usuario import crear_usuario_form

from ..backend.form_create_user_state import FormCreateUserState

###########################        acordion inscripcion 

def acordion_inscripcion_usuario()->rx.Component:
    return rx.accordion.root(
    rx.accordion.item(
        header=_accordion_header_stat("user", "Agregar Usuarios", "teams"),
        #header="Agregar Usuarios",
        #content="The first accordion item's content",
        content=rx.box(
                    rx.vstack(
                        crear_usuario_form(),
                        
                        opciones_despues_de_crear_usuario(),
                    ),
                    
                                #color=rx.color_mode_cond(light="black", dark="white"),
                                #background_color=rx.color_mode_cond(
                                #    light="white", dark="black"
                                #),

                                
                ),
    ),
    rx.accordion.item(
        header=_accordion_header_stat("dollar-sign", "Cobrar Dinero", "positions"),
            
        #header="Cobrar Dinero",
        content="The second accordion item's content",
    ),
    rx.accordion.item(
        header=_accordion_header_stat("graduation-cap", "Seleccionar Cursos", "colleges"),
            
        #header="Seleccionar Cursos",
        content="The third accordion item's content",
    ),
    collapsible=True,
    #width="300px",
    type="multiple",
    color_scheme="grass",
    #variant="ghost",
    variant="outline",
    ####
    #width="400px",
    #spacing="6",
    #padding_x=["1.5em", "1.5em", "3em", "5em"],
    #padding_y=["1.25em", "1.25em", "2em"],
    #padding_bottom="1em",

    #######
    #align="center",
    #justify="end",
    justify="",
    #spacing="3",
    #wrap="wrap",
    #width="100%",
    #padding_bottom="1em",
)


#############################  call out e incribir a un curso
def opciones_despues_de_crear_usuario()->rx.Component:
    return rx.cond(
                    
                            ~(FormCreateUserState.error_save_user),###############33  revisar
                            #boton_agregar_otro_usuario(),
                            
                            rx.card(
                                rx.vstack(
                                    rx.callout(
                                        f"Se ha guardardado al Usuario con C.I.: {FormCreateUserState.ci_save} *******",
                                        icon="info",
                                        color_scheme="green",
                                        role="alert",
                                        #style={"margin_top": "10px"}
                                    ),
                                    #rx.vstack(
                                        #informacion_usuario_creado(),
                                        detalle_reguistro_usuario(),
                                        #boton_inscribir_a_cursos(),
                                    #),
                                    
                                    #boton_editar_ultimo_usuario_adicionado(),
                                    
                                    #direction="column",
                                    #direction="row",
                                    #spacing="2",
                                    align="center",
                                    spacing="3",
                                    #flex_direction=[
                                     #   "column",
                                    #    "row",
                                    #    "row",
                                    #],
                                ),
                            ),
                            
                            


                        ),
def detalle_reguistro_usuario()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Estado"),
                rx.data_list.value(
                    rx.badge(
                        f"Habilitado como:{FormCreateUserState.list_p_u_creado[0].tipo_u}",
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
                rx.data_list.value(f"{FormCreateUserState.list_p_u_creado[0].nombre} {FormCreateUserState.list_p_u_creado[0].paterno} {FormCreateUserState.list_p_u_creado[0].materno}"),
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
    ),

##########
def _accordion_header_stat(icon: str, text: str, item: str) -> rx.Component:
    return rx.hstack(
        rx.icon(icon, size=24),
        rx.heading(text + f" ({(State.selected_items[item].length())})", size="5"),
        #rx.heading(text + f" ({(State.selected_items[item].length())})", size="5"),
        
        spacing="2",
        align="center",
        width="100%",
    )
