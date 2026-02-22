import reflex as rx


def form_field(
    label: str,
    placeholder: str,
    type: str,
    name: str,
    icon: str,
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
                    placeholder=placeholder, type=type, default_value="" if default_value is None else default_value
                ),
                as_child=True,
            ),
            direction="column",
            spacing="1",
        ),
        name=name,
        width="100%",
    )

def form_field_variables_con_estados(
    label: str,
    placeholder: str,
    type: str,
    name: str,
    icon: str,
    onchange_function: callable,
    default_value: str = "",

) -> rx.Component:
    return rx.flex(
            rx.hstack(
                rx.icon(icon, size=16, stroke_width=1.5),
                rx.text(label),
                align="center",
                spacing="2",
            ),
           
            rx.input(
                    placeholder=placeholder, 
                    type=type, 
                    default_value="" if default_value is None else default_value,
                    on_change=onchange_function
                ),
                
            direction="column",
            spacing="1",
            width="100%",
        ),
####################
def form_field_(
    label: str, placeholder: str, type: str, name: str
) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder, type=type
                ),
                as_child=True,
            ),
            direction="column",
            spacing="1",
        ),
        name=name,
        width="100%",
    )

# def form_field_variables_con_imagen(
#     label: str,
#     nombre_archivo_imagen: str,
#     type: str,
#     nombre_archivo: str,
#     icon: str,
#     on_click_function: callable,
#     default_value: str = "",

# ) -> rx.Component:
#     return rx.flex(
#             rx.hstack(
#                 rx.icon(icon, size=16, stroke_width=1.5),
#                 rx.text(label),
#                 align="center",
#                 spacing="2",
#             ),
#             rx.cond(
#                 nombre_archivo=="",
#                 rx.fragment(
#                     rx.image(
#                         src="/image-photo-svgrepo-com.svg", 
#                         width="auto",
#                         height="80px" ,
#                         on_click=on_click_function
#                     ),
#                 ),
#                 rx.fragment(
#                     rx.image(
#                         src=rx.get_upload_url(f"./{nombre_archivo}"), 
#                         width="auto",
#                         height="100px" 
#                     ),
#                 ),
#             ),
#             # rx.image(
#             #     src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), 
#             #     width="auto",
#             #     height="100px" 
#             # ),

#             # rx.input(
#             #         placeholder=placeholder, 
#             #         type=type, 
#             #         default_value="" if default_value is None else default_value,
#             #         on_change=onchange_function
#             #     ),
                
#             direction="column",
#             spacing="1",
#             width="100%",
#         ),
        
#     #     width="100%",
#     # )
# ##############

# def form_field_atributos_con_estados(
#     label: str,
#     placeholder: str,
#     type: str,
#     name: str,
#     icon: str,
#     default_value: str = "",

# ) -> rx.Component:
#     return rx.flex(
#             rx.hstack(
#                 rx.icon(icon, size=16, stroke_width=1.5),
#                 rx.form.label(label),
#                 align="center",
#                 spacing="2",
#             ),
#             #rx.form.control(
#                 rx.input(
#                                 placeholder=placeholder,
#                                 #value=TextAreaFeedbackState.feedback,
#                                 #on_change=TextAreaFeedbackState.set_feedback,
#                                 resize="vertical",
#                                 name=name,default_value=default_value,
             
#                             ),
#                 # rx.input(
#                 #     placeholder=placeholder, type=type, default_value=default_value
#                 # ),
#                 #as_child=True,
#             #),
#             direction="column",
#             spacing="1",
#             #width="100%",
#         ),
        