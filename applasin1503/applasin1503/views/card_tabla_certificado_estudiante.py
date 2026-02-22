import reflex as rx

#from ..views.tabla_certificados_estudiante import TableCertificadosEstudianteState

def titulo_del_card_certificados(
        persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str) -> rx.Component:

    return rx.hstack(
            rx.image(src="/logo_i.png",width="50px", height="auto"),
                rx.vstack(
                    rx.heading(f"{paterno} {materno} {nombre}"),
                    rx.text(
                        "estudainte destacado por con notas sobresalientes con un promedio de 80 sobre 100",
                    ),
                ),
    ),

def card_certificados_tabla_estudiante(persona_id:int,nombre:str,paterno:str,materno:str,ci:str,username:str,email:str,celular:str,tipo_u:str) -> rx.Component:
    return rx.vstack(
            rx.card(
                titulo_del_card_certificados(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
            #card_certificados_tabla_estudiante(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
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
                    rx.data_list.label("Name"),
                    rx.data_list.value("Developer Success"),
                    align="center",
                ),
                rx.data_list.item(
                    rx.data_list.label("Email"),
                    rx.data_list.value(
                        rx.link(
                            "success@reflex.dev",
                            href="mailto:success@reflex.dev",
                        ),
                    ),
                ),
                rx.data_list.item(
                    rx.data_list.label("Company"),
                    rx.data_list.value(
                        rx.link(
                            "Reflex",
                            href="https://reflex.dev",
                        ),
                    ),
                ),
            ),

        ),
        #tabla_certificados(),
        #TableCertificadosEstudianteState.main_table_certificados_estudiante(),
    ),
# import pandas as pd
# def tabla_certificados()->rx.Component:
    

#    nba_data = pd.read_csv(
#        "https://media.geeksforgeeks.org/wp-content/uploads/nba.csv"
#    )
#    ...
#    return rx.data_table(
#        data=nba_data[["Name", "Height", "Age"]],
#        pagination=True,
#        search=True,
#        sort=True,
#    )