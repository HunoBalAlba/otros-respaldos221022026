from ..templates import template
#from app_lasin_11junio.templates import template
#######
import reflex_chakra as rc

import reflex as rx
# import requests as rq
# import re
from ..backend.login_state import LoginState


   
@template(route="/login",title="Inicio de sesion")
def login()->rx.Component:
    return rx.vstack(
        rx.cond( 
            ~LoginState.estado,
            #rx.fragment(),         
            rx.fragment(
                rx.section(
                #menu_opciones_de_usuario("gato",25),
                #rx.section(
                rx.flex(
                    #
                    rx.image(src='/logo_i.png',width="300px",border_radius="15px,50px"),
                    rx.heading('Inicio de Sesión'),
                    rx.form.root(
                        rx.flex(
                            field_form_component_general("Usuario","Ingrese su cedula de identidad","Ingrese un nombre de usuario válido","username",
                                                        LoginState.set_username,LoginState.user_invalid_cedula_identidad),

                            #field_form_component_general("Usuario","Ingrese su correo","Ingrese un correo válido","username",
                            #                            LoginState.set_username,LoginState.user_invalid),

                            field_form_component("Contraseña","Ingrese su contraseña","password",
                                                LoginState.set_password,"password"),

                            rx.form.submit(
                                rx.cond(
                                    LoginState.loader,
                                    #rx.chakra.spinner(color="red",size="xs"),
                                    rc.spinner(color="red",size="xs"),
                                    rx.button(
                                        "Iniciar sesión",
                                        disabled=LoginState.validate_fields,
                                        width="30vw"
                                    ),
                                ),
                                as_child=True,
                            ),
                            direction="column",
                            justify="center",
                            align="center",
                            spacing="2",
                        ),
                        rx.cond(
                            LoginState.error,
                            rx.callout(
                                "Credenciales incrrectas",
                                icon="triangle_alert",
                                color_scheme="red",
                                role="alert",
                                style={"margin_top": "10px"}
                            ),
                        ),
                        on_submit=LoginState.loginService,
                        reset_on_submit=True,
                        width="90%",
                    ),
                    width="100%",
                    direction="column",
                    align="center",
                    justify="center",
                ),
                #style=style_section,
                justify="center",
                width="100%",

            ),
        ),
            #return rx.section(
            
        rx.cond(
            LoginState.estado,
            rx.fragment(
                rx.center(
                    rx.image(src="/nerd-radar-nerd.gif", height="100%"),
                    #background_color="var(--plum-3)",
                    background_color="black",
                    border_radius="10px",
                    width="100%",
                    margin="16px",
                    padding="16px",
                    on_click=LoginState.cerrar_sesion_dd(),
                ),
                
            ),
        ),
        ),
        justify="center",
        width="100%",
    )


def field_form_component(label:str,placeholder:str,name_var:str,
                         on_change_function,type_field:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(  #rx.input.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name_var,
                    type=type_field,
                    required=True,

                ),
                as_child=True,
            ),
            rx.form.message(
                "El Campo no puede ser nulo",
                match="valueMissing",
                color="red",
            ),
            direction="column",
            spacing="2",
            align="stretch",
        ),
        name=name_var,
        width="30vw"

    )

def field_form_component_general(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    required=True
                ),
                as_child=True
            ),
            rx.form.message(
                message_validate,
                name=name,
                match="valueMissing",
                force_match=show,
                color="red"
            ),
            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        width="30vw"
        #width="500px"

    )

style_section={
    "height":"90vh",
    "width":"80%",
    "margin":"auto",
}


def cerrar_sesion_user_dialogo_component()->rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(rx.button(rx.icon('trash-2'))),
        rx.dialog.content(
            rx.dialog.title('Cerrar sesion'),
            rx.dialog.description('está seguro de salir de la cuenta de usuario: '+LoginState.name),
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        'Cancelar',
                        color_scheme='gray',
                        variant='soft'
                    ),
                ),
                rx.dialog.close(
                    rx.button('Confirmar',on_click=LoginState.cerrar_sesion_dd),

                ),
                spacing="3",
                margin_top="16px",
                justify="end",
            )
        )
    )


