import reflex as rx

#from ..backend.backend import State
from ..backend.estado_global import EstadoGlobal

def form_field(
    label: str,
    placeholder: str,
    type: str,
    name: str,
    icon: str,
    on_change_function,
    default_value: str = "",
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.hstack(
                rx.icon(icon, size=16, stroke_width=1.5),
                rx.form.label(label),
                align="center",
                spacing="2",
            ),
            rx.form.control(
                rx.input(
                    placeholder=placeholder, type=type, default_value=default_value,

                    on_change=on_change_function,
                ),
                as_child=True,
            ),
            direction="column",
            spacing="1",
        ),
        name=name,
        width="100%",
    )

def form_field_password_eye(
    label: str,
    placeholder: str,
    type: str,
    name: str,
    icon: str,
    icon_eye:str,
    bool_eye:bool,
        on_change_function,
    default_value: str = "",
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.flex(
                rx.hstack(
                rx.icon(icon, size=16, stroke_width=1.5),
                rx.form.label(label),
                align="center",
                spacing="2",
            ),
            rx.spacer(),
            #rx.icon(tag=icon_eye, size=20),
            rx.button(rx.icon(tag=icon_eye, size=20),variant="ghost",on_click=EstadoGlobal.evento_ver_contraseña(bool_eye )),
            spacing="2",
            flex_direction=["row", "row", "row"],
            align="center",
            width="100%",
            top="0px",
            ),
            
            #rx.flex(
            #rx.button(rx.icon(tag=icon_eye, size=20),variant="ghost"),
            rx.form.control(
                
                    rx.input(
                        placeholder=placeholder,
                          type=type, 
                          on_change=on_change_function,
                          #value=EstadoGlobal.contraseña,
                    ),
                    as_child=True,
                ),
                #rx.button(rx.icon(tag=icon_eye, size=20),variant="ghost"),
                #spacing="2",
                #direction="row",
                #flex_direction=["row","row"],
                #align="center",
                #width="100%",
                #top="0px",
                
            #),
            direction="column",
            spacing="1",
        ),
        name=name,
        width="100%",
    )
