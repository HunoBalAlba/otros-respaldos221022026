import reflex as rx

#from ..backend.backend import Customer, State
from ..backend.estado_global import EstadoGlobal
from ..components.form_field import form_field,form_field_password_eye
from ..components.gender_badges import gender_badge

def tabas_inicio_sesion():
    return rx.tabs.root(
        rx.tabs.list(
            rx.tabs.trigger("Iniciar sesión", value="tab1"),
            rx.tabs.trigger("Registrar una cuenta", value="tab2"),
        ),
        rx.tabs.content(
            #rx.text("item on tab 1"),
            iniciar_sesion(),
            value="tab1",
        ),
        rx.tabs.content(
            #rx.text("item on tab 2"),
            crear_cuenta(),
            value="tab2",
        ),
        default_value="tab2",
    )

def crear_cuenta():
    return (
        rx.card(
            rx.vstack(
            
                registrar_usuario(),
                rx.divider(),
                rx.link("¿ya tienes una cuenta? ¡iniciar sesión!", href="https://reflex.dev/"),

                #no_soy_un_robot(),
                # flex_direction=[
                #     "column-reverse",
                #     "column-reverse",
                #     "column-reverse",
                #     "column",
                # ],
                # # padding=["0.5em", "0.5em", "1em"],
                # # spacing="5",
            
            #width=["100%", "100%", "100%", "100%"],
            
        ),
        ),
    )


def iniciar_sesion():
    return (
        rx.card(
            rx.vstack(
            
                form_iniciar_sesion(),
                rx.divider(),
                
                rx.link("¿Olvidaste tú contraseña?", href="https://reflex.dev/"),
                # no_soy_un_robot(),
                # flex_direction=[
                #     "column-reverse",
                #     "column-reverse",
                #     "column-reverse",
                #     "column",
                # ],
                # padding=["0.5em", "0.5em", "1em"],
                # spacing="5",
           
            #width=["100%", "100%", "100%", "100%"],
            padding="2em",
            
        ),
        ),
    )


class FormCheckboxState(rx.State):
    form_data: dict = {}

    @rx.event
    def handle_submit(self, form_data: dict):
        """Handle the form submit."""
        print(form_data)
        self.form_data = form_data
        
def no_soy_un_robot():
    return rx.card(
        rx.vstack(
            rx.heading("Example Form"),
            rx.form.root(
                rx.hstack(
                    rx.checkbox(
                        name="checkbox",
                        label="Accept terms and conditions",
                    ),
                    rx.button("Submit", type="submit"),
                    width="100%",
                ),
                on_submit=FormCheckboxState.handle_submit,
                reset_on_submit=True,
            ),
            rx.divider(),
            rx.hstack(
                rx.heading("Results:"),
                rx.badge(
                    FormCheckboxState.form_data.to_string()
                ),
            ),
            align_items="left",
            width="100%",
        ),
        width="50%",
    )

def registrar_usuario() -> rx.Component:
    return rx.vstack(

        rx.hstack(
                rx.badge(
                    rx.icon(tag="users", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.heading(
                        "Registrar una cuenta",
                        weight="bold",
                        margin="0",
                    ),
                    rx.text(
                        "Asegurese de crear una cuenta con datos personales reales, una vez creada la cuenta no podras modificar los nombres y apellidos",
                    ),
                    spacing="1",
                    height="100%",
                    align_items="start",
                ),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                rx.form.root(
                    rx.flex(
                        rx.hstack(
                            # Cédula de identidad
                            form_field(
                                "C.I.",
                                "Cédula de identidad",
                                "text",
                                "ci",
                                "key",
                                EstadoGlobal.set_ci,
                            ),
                            # Nombres
                            form_field(
                                "Nombres",
                                "Nombres",
                                "text",
                                "nombres",
                                "user",
                                EstadoGlobal.set_nombres,
                            ),
                            spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            # Primer Apellido
                            form_field(
                                "Primer Apellido",
                                "Primer Apellido",
                                "text",
                                "primer_apellido",
                                "user",
                                EstadoGlobal.set_primer_apellido,
                            ),
                            # Segundo Apellido
                            form_field(
                                "Segundo Apellido",
                                "Segundo Apellido",
                                "text",
                                "segundo_apellido",
                                "user",
                                EstadoGlobal.set_segundo_apellido,
                            ),
                            spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            # Correo electronico
                            form_field(
                                "Correo electronico",
                                  "user@reflex.dev", 
                                  "email", 
                                  "correo_e", 
                                  "mail",
                                  EstadoGlobal.set_email,
                            ),
                            
                            width="100%",
                        ),
                        rx.hstack(
                            # Contraseña
                            form_field(
                                "Contraseña",
                                  "**********", 
                                  "password", 
                                  "contrseña", 
                                  "key",
                                  EstadoGlobal.set_contraseña,

                            ),
                            # Confirmar contraseña
                            form_field(
                                "Confirme la Contraseña", 
                                "**********", 
                                "password", 
                                "confirmar_contrseña", 
                                "key",
                                EstadoGlobal.set_confirmar_contraseña
                            ),
                            spacing="3",
                            width="100%",
                        ),
                        
                        # tipo usuario
                        rx.vstack(
                            rx.hstack(
                                rx.icon("user-round", size=16, stroke_width=1.5),
                                rx.text("Seleccionar tipo de usuario"),
                                align="center",
                                spacing="2",
                            ),
                            rx.select(
                                ["Estudiante", "Docente", "Administrador"],
                                #placeholder="Seleccionar tipo de usuario",
                                default_value="Estudiante",
                                name="tipo_usuario",
                                on_change=EstadoGlobal.set_tipo_usuario,
                                value=EstadoGlobal.tipo_usuario,
                                direction="row",
                                as_child=True,
                                required=True,
                                width="100%",
                            ),
                            width="100%",
                        ),

                        rx.divider(),
                        rx.hstack(
                            rx.checkbox(
                                name="checkbox",
                                label="No soy un robot",
                            ),
                            #rx.button("Submit", type="submit"),
                            width="100%",
                        ),
                        
                        width="100%",
                        direction="column",
                        spacing="3",
                    ),
                    #no_soy_un_robot(),
                    
                    rx.flex(
                       
                            rx.button(
                                "Cancelar",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        
                        rx.form.submit(
                            #rx.dialog.close(
                                rx.button("Registrar Cuenta",on_click=EstadoGlobal.registrar,),
                            #),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    #on_submit=EstadoGlobal.registrar,
                    reset_on_submit=True,
                ),
                width="100%",
                direction="column",
                spacing="4",
            ),
            width="100%",
            #max_width="450px",
            # justify=["end", "end", "start"],
            # padding="1.5em",
            # border=f"2.5px solid {rx.color('accent', 7)}",
            # border_radius="25px",
        ),
    


def form_iniciar_sesion() -> rx.Component:
    return rx.vstack(

        rx.hstack(
                rx.badge(
                    rx.icon(tag="rectangle-ellipsis", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.heading(
                        "Iniciar Sesión",
                        weight="bold",
                        margin="0",
                    ),
                    rx.text(
                        "Use las credenciales correctas. toda actividad se esta supervisando",
                    ),
                    spacing="1",
                    height="100%",
                    align_items="start",
                ),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                rx.form.root(
                    rx.flex(
                        rx.flex(
                            # nombre de usuario
                            form_field(
                                "Usuario",
                                "Correo electrónico.",
                                "text",
                                "usuario",
                                "user",
                                EstadoGlobal.set_email
                            ),
                            rx.cond(
                                ~EstadoGlobal.ver_contraseña,
                                rx.hstack(
                                    # contraseña
                                    form_field_password_eye(
                                        "Contraseña",
                                        "Contraseña",
                                        "password",
                                        "contraseña",
                                        "key-round",
                                        "eye",
                                        True,
                                        EstadoGlobal.set_contraseña,
                                    ),
                                    #rx.button(rx.icon(tag="eye", size=20),variant="ghost"),
                                ),

                            ),
                            rx.cond(
                                EstadoGlobal.ver_contraseña,
                                rx.hstack(
                                    # contraseña
                                    form_field_password_eye(
                                        "Contraseña",
                                        "Contraseña",
                                        "text",
                                        "contraseña",
                                        "key-round",
                                        "eye-off",
                                        False,
                                        EstadoGlobal.set_contraseña,
                                    ),
                                    #rx.button(rx.icon(tag="eye-off", size=20),variant="ghost"),
                                ),
                                
                            ),
                            
                            width="100%",
                            direction="column",
                            spacing="3",
                        ),
                       
                        width="100%",
                        direction="column",
                        spacing="3",
                    ),
                    #sno_soy_un_robot(),
                    rx.flex(
                       
                            rx.button(
                                "Cancelar",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        
                        rx.form.submit(
                            #rx.dialog.close(
                                rx.button("Iniciar Sesión",on_click=EstadoGlobal.autenticar,),
                            #),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    #on_submit=EstadoGlobal.autenticar,
                    reset_on_submit=False,
                ),
                width="100%",
                direction="column",
                spacing="4",

            ),
            width="100%",
            #max_width="450px",
            #justify="center",
            #padding="5em",
            # border=f"2.5px solid {rx.color('accent', 7)}",
            # border_radius="25px",
        ),
    

