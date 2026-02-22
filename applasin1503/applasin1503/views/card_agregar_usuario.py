import reflex as rx

#from ..backend.table_state_users import TableStateUsers


from typing import Union, List
#from ..backend.user_state import UserState
from ..backend.form_create_user_state import FormCreateUserState
from ..backend.form_edit_user_state import FormEditUserState
#FormEditUserState
#from ..views.card_inscribir_a_cursos import event_form
from ..backend.login_state import LoginState
#crear_usuario_form

def crear_usuario_form() -> rx.Component:
    return rx.card(
    #return rx.flex(
            
            rx.form.root(
                rx.flex(
                    #rx.text("La contraseña y el nombre de usuario ", color_scheme="cyan",size="2",
                    rx.text("La contraseña y el nombre de usuario es la CEDULA DE IDENTIDAD",size="3", weight="bold"),
                        #rx.text(" es la CEDULA DE IDENTIDAD", color_scheme="cyan",size="2",weight="bold"),
                    rx.cond(
                            FormCreateUserState.getEs_duplicado_ci,#~(FormCreateUserState.error_save_user),###############33  revisar
                                    rx.callout(
                                        f"EL CI {FormCreateUserState.ci} ya existe : pertenece a {(FormCreateUserState.getCi_nombre_existe)} ",
                                        icon="triangle_alert",
                                        color_scheme="red",
                                        role="alert",
                                        #style={"margin_top": "10px"}
                                    ),
                             
                        ),
                    rx.flex(
                            field_form_component_general_numeric_ci("Cedula de Identidad",
                            "Ingrese su cedula de identidad","EL CI ya existe","ci",
                                                        FormCreateUserState.cambiar_imput_ci,FormCreateUserState.getEs_duplicado_ci),

                            field_form_component_general("Nombres","Ingrese sus Nombres","Ingrese un nombre válido","nombre",
                                                        FormCreateUserState.set_nombre,FormCreateUserState.nombre_tienen_numeros,True,FormCreateUserState.nombre.upper()),

                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    rx.flex(
                        field_form_component_general("Primer Apellido","Ingrese su Primer Apellido","Ingrese un Apellido válido","paterno",
                                                        FormCreateUserState.set_paterno,FormCreateUserState.paterno_tienen_numeros,True,FormCreateUserState.paterno.upper()),
                        field_form_component_general("Segundo Apellido","Ingrese su segundo Apellido","Ingrese un Apellido válido","materno",
                                                        FormCreateUserState.set_materno,FormCreateUserState.materno_tienen_numeros,False,FormCreateUserState.materno.upper()),

                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),

                    form_select(label="Elija el Tipo de Usuario",lista=FormCreateUserState.values,name="tipo_u"
                                ,on_chage_function=FormCreateUserState.set_tipo_u,valor_pordefecto=FormCreateUserState.tipo_u),
                    
                    rx.flex(
                        field_form_component_general("Correo Electrónico","lasin_info@mail.com","Ingrese un correo electrónico válido","email",
                                                        FormCreateUserState.set_email,FormCreateUserState.email_format_invalid,False,FormCreateUserState.email),
                        field_form_component_general_numeric_celular("Numero de celular","Ingrese un número de celular","Ingrese un número de telefono válido","celular",
                                                        FormCreateUserState.set_celular,FormCreateUserState.invalid_celular),

                        spacing="3",
                        flex_direction=[
                            "column",
                            "row",
                            "row",
                        ],
                    ),
                    #rx.flex(
                        rx.text("recomendar cambiar la contraseña la primera vez que ingrese como usuario",size="3",      weight="bold"),
                        #rx.text(" la primera vez que\n ingrese como usuario", color_scheme="cyan",size="2",  weight="bold"),

                        #rx.text(f" FormCreateUserState.validate_fields  {FormCreateUserState.validate_fields}"),
                        # rx.text(f" ci_existe_en_la_base_datos  {FormCreateUserState.ci_existe_en_la_base_datos}"),
                        # rx.text(f" self.ci_empty  {FormCreateUserState.ci_empty}"),
                        # #self.ci_empty
                        # rx.text(f" elf.nombre_tienen_numeros  {FormCreateUserState.nombre_tienen_numeros}"),
                        # rx.text(f" paterno_tienen_numeros  {FormCreateUserState.paterno_tienen_numeros}"),
                        # rx.text(f" materno_tienen_numeros  {FormCreateUserState.materno_tienen_numeros}"),

                        # rx.text(f" invalid emadil   {FormCreateUserState.invalid_email }"),
                        # rx.text(f" invalid_celular {FormCreateUserState.invalid_celular}"),

      
                    #),
                    rx.cond(
                        FormCreateUserState.validate_fields,
                        #FormCreateUserState.detalles_habilitado,
                        #rx.fragment(),
                        rx.fragment(
                                rx.callout(
                                "Credenciales incrrectas",
                                icon="triangle_alert",
                                color_scheme="red",
                                role="alert",
                                style={"margin_top": "10px"}
                            ),
                        ),
                            #FormCreateUserState.error_save_user & FormCreateUserState.validate_fields,
                            #FormCreateUserState.validate_fields,

                    ),
                    # rx.cond(
                    #     ~FormCreateUserState.getEs_duplicado_ci,
                    #     rx.vstack(
                    #         detalle_reguistro_usuario(),
                    #     ),
                        
                    # ),
                    
                    rx.form.submit(
                        rx.cond(
                                    True,
                                    #rx.chakra.spinner(color="red",size="xs"),
                                    rx.button(
                                        "Guardar Usuario",
                                        disabled=FormCreateUserState.validate_fields,
                                        #width="30vw"
                                        #on_click=rx.toast.success("se ha creado con exito el usuario!"),
                                    ),
                                    
                                ),
                        as_child=True, 
                    ),

                    ############################
                    # rx.vstack(
                    #     rx.form.field(
                    #         rx.form.control(
                    #             rx.input(
                    #                 name="id_login",
                    #                 #default_value="search",
                    #                 #placeholder="Input text here...",
                    #                 type="hidden",
                    #                 value=f'{(LoginState.id_login)}',
                    #                 #required=False,
                                    
                    #             ),
                    #             as_child=True
                    #         ),
                            
                    #     ),
                    #         direction="column",
                    #         spacing="0",
                    #         width="100%",
                    #         #align="stretch",
                    #         style={'height':'0px','width':'0px'}
                            
                    # ),
                    

                    ##############################3
                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                

                #on_submit=lambda form_data: rx.window_alert(                    form_data.to_string()                ),
                on_submit=FormCreateUserState.create_new_user((LoginState.id_administrador_login)),
                reset_on_submit=True,
                #width="100%",
                #reset_on_submit=False,
                
            ),
            #width="90%",
            width="100%",
            direction="column",
            spacing="4",
            justify='center',
            align='center',

            ####################
            color=rx.color_mode_cond(light="black", dark="white"),
        ),
        #size="3",
    #)

# def boton_inscribir_a_cursos()->rx.Component:
#     #rx.redirect("/g_usuarios")
#     return rx.button("Inscrir a cursos",on_click=rx.redirect(
#             "/g_cursos"
#         ),)
# def boton_agregar_otro_usuario()->rx.Component:
#     #rx.redirect("/g_usuarios")
#     return rx.button("Agregar nuevo usuario",on_click=FormCreateUserState.reset_de_ci_save)

# def boton_editar_ultimo_usuario_adicionado()->rx.Component:
#     #rx.redirect("/g_usuarios")
#     return rx.button(
#         "Editar",
                     
#         #on_click=FormCreateUserState.recargar_edit_user(),
#     )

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
        #width="30vw"
        width="100%",

    )
def field_form_component_ci(label:str,placeholder:str,name_var:str,
                         on_change_function,type_field:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    #rx.input.input(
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
        #width="30vw"
        width="100%",
    )


def field_form_component_general(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show,requerido:bool,mayusculas:str)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.flex(
                rx.hstack(
                    rx.form.label(label,rx.cond(
                        requerido,
                        rx.text.span("*", color="red"),
                    ),
                    ),
                    
                    
                ),
                
                rx.hstack(
                    rx.form.message(
                        #message_validate,
                        rx.icon("octagon_x", color="red"),
                        name=name,
                        match="valueMissing",
                        force_match=show,
                        color="red"
                    ),
                    rx.form.message(
                        #message_validate,
                        rx.icon("circle_check_big", color="green"),
                        name=name,
                        match="valueMissing",
                        force_match=~ show,
                        color="red"
                    ),
                ),
                justify="between",
            ),
            
            
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    #value=mayusculas,
                    required=requerido
                ),
                as_child=True
            ),
            
            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        ##width="30vw", ########
        width="100%",
    )

def field_form_component_general_numeric_ci(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show:bool)->rx.Component:
    return rx.form.field(
        rx.flex(
            
            rx.flex(
                rx.hstack(
                    rx.form.label(label,rx.text.span("*", color="red"),),
                    
                ),
                
                rx.hstack(
                    rx.cond(
                        ~FormCreateUserState.ci_es_numero | show,
                        rx.form.message(
                            #message_validate,
                            rx.icon("octagon_x", color="red"),#size=20
                            name=name,
                            match="valueMissing",
                            force_match=True,
                            color="red"
                        ),
                    ),
                    rx.cond(
                        FormCreateUserState.ci_es_numero & ~show,
                        rx.form.message(
                            #message_validate,
                            rx.icon("circle_check_big", color="green"),
                            name=name,
                            match="valueMissing",
                            force_match=True,
                            color="red"
                        ),
                    ),
                ),
                justify="between",
            ),
            
            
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
            rx.flex(
                rx.hstack(
                    rx.form.label(label,rx.text.span("*", color="red"),),
                    
                ),
                
                rx.hstack(
                    rx.form.message(
                        #message_validate,
                        rx.icon("octagon_x", color="red"),
                        name=name,
                        match="valueMissing",
                        force_match=show,
                        color="red"
                    ),
                    rx.form.message(
                        #message_validate,
                        rx.icon("circle_check_big", color="green"),
                        name=name,
                        match="valueMissing",
                        force_match=~ show,
                        color="red"
                    ),
                ),
                justify="between",
            ),
            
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
            
                        

            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        #width="30vw", #########3
        width="100%",
    )
##################################################### con otro ejemplo de dialog..
def create_user_dialogo_component_222()->rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.trigger(
            rx.button("Delete Users", color_scheme="red"),
        ),
        rx.alert_dialog.content(
            
            rx.inset(
                #contact_form(),
                side="x",
                margin_top="24px",
                margin_bottom="24px",
            ),
            rx.flex(
                rx.alert_dialog.cancel(
                    rx.button(
                        "Cancel",
                        variant="soft",
                        color_scheme="gray",
                    ),
                ),
                
                spacing="3",
                justify="end",
            ),
            style={"max_width": 500},
        ),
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
            rx.hstack(
                rx.form.label(label),
                rx.text.span("*", color="red"),
            ),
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
###############################33

def detalle_reguistro_usuario()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        f"{FormCreateUserState.tipo_u}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("CI"),
                rx.data_list.value(f"{FormCreateUserState.ci}"),
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre"),
                rx.data_list.value(f"{FormCreateUserState.nombre} {FormCreateUserState.paterno} {FormCreateUserState.materno}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Email"),
                rx.data_list.value(
                    rx.link(
                        f"{FormCreateUserState.email}",
                        href="mailto:success@reflex.dev",
                    ),
                ),
            ),
            rx.data_list.item(
                rx.data_list.label("Telefono Celular"),
                rx.data_list.value(
                    rx.link(
                        f"{FormCreateUserState.celular}",
                        href="https://reflex.dev",
                    ),
                ),
            ),
        ),
        width="100%",
    ),

###############
def form_select(    label:  str, lista: List, name: str,on_chage_function,valor_pordefecto) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            
                rx.select(
                    lista,
                    #SelectState3.values,
                    value=valor_pordefecto,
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
