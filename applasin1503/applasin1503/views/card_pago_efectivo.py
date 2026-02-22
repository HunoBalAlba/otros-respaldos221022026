import reflex as rx
import reflex as rx
from typing import Union, List
from ..backend.backend import State

from ..backend.pago_efectivo_state import PagoEfectivoState
from ..model.song_model import SongModel


import reflex as rx

#from ..backend.table_state_users import TableStateUsers

#from ..backend.user_state import UserState
from ..backend.form_create_user_state import FormCreateUserState
from ..backend.form_edit_user_state import FormEditUserState
#FormEditUserState
#from ..views.card_inscribir_a_cursos import event_form
from ..backend.login_state import LoginState
#crear_usuario_form

from ..backend.inscripcion_cursos_state import IncripcionCursosState


def display_row(row:List):
    return rx.hstack(
        rx.foreach(
            row,
            lambda item: rx.box(
                item,
                border="1px solid black",
                padding="0.5em",
            ),
        ),
    )

  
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
        on_click=IncripcionCursosState.cambiar_nombre(*(persona_id,f'{LoginState.id_login}',nombre,paterno,materno,ci,tipo_u)),
  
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
                        on_click=IncripcionCursosState.setvar("search_value", ""),
                        display=rx.cond(IncripcionCursosState.search_value, "flex", "none"),
                    ),
                    value=IncripcionCursosState.search_value,
                    placeholder="Buscar a Patrocinador...",
                    size="3",
                    max_width="250px",
                    width="100%",
                    variant="surface",
                    color_scheme="gray",
                    on_change=IncripcionCursosState.set_search_value,
                ),
            ),
            
            rx.scroll_area(
                rx.flex(
                    rx.foreach(
                        IncripcionCursosState.obtener_lista_estudiantes,
                        #IncripcionCursosState.getListaEstudiantes,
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



"""
rx.divider,
            rx.flex(
                card_song("The Less I Know", "T", "Rock"),
                card_song("Breathe Deeper", "ZB", "Rock"),
                card_song("Let It Happen", "TF", "Rock"),
                card_song("Borderline", "ZB", "Pop"),
                card_song("Lost In Yesterday", "TO", "Rock"),
                card_song("Is It True", "TO", "Rock"),
                direction="column",
                spacing="1",
            ),
"""


#####################################################################



def formulario_pago_efectivo() -> rx.Component:
    return rx.card(
    
           rx.form.root(
                    rx.flex(
                        



                            field_form_monto_pago_efectivo('* Monto',
                            "Ingrese monto","ingrese un valor positivo","monto",
                                                        PagoEfectivoState.set_monto,True),
                            #field_form_component_general_numeric_ci("* Saldo",
                            #"Ingrese saldo","ingrese un valor positivo","saldo",
                            #                            PagoEfectivoState.set_saldo,False),
                            #field_form_component_general_numeric_celular("* A Cuenta",
                            #"0","ingrese un valor positivo","a_cuenta",
                            #                            PagoEfectivoState.set_a_cuenta,False),
                            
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
                
                align="center",
                width="100%",
    )


def field_form_monto_pago_efectivo(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder="placeholder",
                    #on_change=on_change_function,
                    name=name,
                    #type="tel",
                    required=True
                ),
               # as_child=True
            ),
            rx.cond(
                FormCreateUserState.invalid_celular,
                rx.form.message(
                    "Ingrese solo números",
                    name=name,
                    match="valueMissing",
                    force_match=show,
                    color="red"
                ),
            ),
                        

            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        #width="30vw", #########3
        width="100%",
    )       


def boton_inscribir_a_cursos()->rx.Component:
    #rx.redirect("/g_usuarios")
    return rx.button("Inscrir a cursos",on_click=rx.redirect(
            "/g_cursos"
        ),)
def boton_agregar_otro_usuario()->rx.Component:
    #rx.redirect("/g_usuarios")
    return rx.button("Agregar nuevo usuario",on_click=FormCreateUserState.reset_de_ci_save)

def boton_editar_ultimo_usuario_adicionado()->rx.Component:
    #rx.redirect("/g_usuarios")
    return rx.button(
        "Editar",
                     
        #on_click=FormCreateUserState.recargar_edit_user(),
    )

def create_user_dialogo_component()->rx.Component:
    #print(" +++++++*********************************************************")
    #obtener_lista_años()
    #print(" +++++++++++++++++++++++++++++++++++++               *************")
    FormCreateUserState.reset_de_atributos
    #FormCreateUserState.reset_de_ci_save
        
    return rx.dialog.root(
        rx.dialog.trigger(rx.button('Crear Usuario',size='2')),
        rx.dialog.content(
            rx.flex(
                #rx.dialog.title('Crear usuarioooo'),
                #https://reflex.dev/docs/recipes/content/forms/
                #https://reflex.dev/docs/recipes/auth/signup-form/
                #https://reflex.dev/docs/recipes/others/chips/
                #create_user_form(),
                
                #contact_form(),
                #crear_usuario_form(),
                justify='center',
                align='center',
                direction='column',
            ),
            rx.flex(
                rx.dialog.close(
                    rx.button('cancelar',color_scheme='gray',variant='soft'),
                ),
                spacing="3",
                margin_top="16px",
                justify="end",
                
            ),
            style={'width':'400px'}
            #style={'width':'300px'}
        ),
       
    )


#############################################################################3 
######################################################### state para el manejo de ci u validadcion si exixte o no

class TextfieldControlled(rx.State):
    text: str = "Hello World!"


def controlled_example():
    return rx.vstack(
        rx.heading(TextfieldControlled.text),
        rx.input(
            placeholder="Search here...",
            value=TextfieldControlled.text,
            on_change=TextfieldControlled.set_text,
        ),
    )

################################################3333   crear etiquetas para el formulario



def field_form_component_general_numeric_ci(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    type="tel",
                    required=True
                ),
                as_child=True
            ),
            rx.cond(
                ~FormCreateUserState.ci_es_numero,
                rx.form.message(
                    "Ingrese solo números",
                    name=name,
                    match="valueMissing",
                    force_match=True,
                    color="red"
                ),
            ),
            rx.cond(
                show,
                #show,
                rx.form.message(
                    f"Ya existe el usuario con el CI: {FormCreateUserState.ci}",
                    name=name,
                    match="valueMissing",
                    force_match=True,
                    color="red"
                ),
            ),
            

            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        #width="30vw",   #############
        width="100%",
    )

def field_form_component_general_numeric_celular(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    type="tel",
                    disabled=True,
                    
                ),
                as_child=True
            ),
            rx.cond(
                FormCreateUserState.invalid_celular,
                rx.form.message(
                    "Ingrese solo números",
                    name=name,
                    match="valueMissing",
                    force_match=show,
                    color="red"
                ),
            ),
                        

            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        #width="30vw", #########3
        width="100%",
    )
###################################   colocar texto a rx.callout

def informacion_usuario_creado()->rx.Component:
    return rx.flex(
        rx.text(
            "This is a ",
            rx.text.strong("paragraph"),
            " element.",
            as_="p",
        ),
        rx.text(
            "This is a ",
            rx.text.strong("label"),
            " element.",
            as_="label",
        ),
        rx.text(
            "This is a ",
            rx.text.strong("div"),
            " element.",
            as_="div",
        ),
        rx.text(
            "This is a ",
            rx.text.strong("span"),
            " element.",
            as_="span",
        ),
        direction="column",
        spacing="3",
    )

def field_form_component_general_id_persona(label:str,placeholder:str,message_validate:str,name:str,
                                 cad:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder="",
                    #on_change=on_change_function,
                    name=name,
                          #required=requerido,
                    hidden=True,
                    max_length=4,
                    size='1',
                    #content_editable=False,
                    #disabled=True,
                    default_value=cad
                ),
                as_child=True
            ),
            
        ),
        name=name,
        ##width="30vw", ########
        width="100%",
    )
