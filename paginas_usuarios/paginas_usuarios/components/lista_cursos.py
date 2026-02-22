import reflex as rx

from ..components.mensajes.mensaje_registrate import  mensaje_registrate

#from ..components.mas_opciones_curso import menu_call_dialog
#from ..components.compartir_vinculo_curso import compartir_enlace_dialog


def curso_11(title, initials: str, genre: str,inicio_clases:str):
    return rx.card(
        rx.flex(
            rx.flex(
                rx.avatar(fallback=initials),
                rx.flex(
                    rx.text(title, size="2", weight="bold"),
                    rx.text(
                        genre, size="1", color_scheme="gray"
                    ),
                    rx.text(
                        inicio_clases, size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                #dialog_mostrar_detalles_curso(),

                #rx.icon(tag="square-arrow-out-up-right"),

                align_items="center",
            ),
            justify="between",
        )
    )
def grid_cards_cursos()->rx.Component:
    return rx.grid(
        # rx.foreach(
        #     rx.Var.range(12),
        #     lambda i: card_curso(i),
        # ),

        # rx.flex(
        #     cuenta_regresiva(),
        #     rx.divider(),
        #     rx.text(
        #         "(6) cursos", size="1", color_scheme="gray"
        #     ),
        #     justify="between",
        #     direction="column",
        #     spacing="3",
        #     align="center",
        # ),
                card_curso("Python I", "PY", "Lunes -viernes 19:00-21:00","20 de Abril, 2025"),
                card_curso_impar("Machine Learning", "ML", "Lunes -viernes 19:00-21:00               gsto","20 de Abril, 2025"),
                card_curso("php mySql", "PHP", "Sábados 08:00-13:00","20 de Abril, 2025"),
                card_curso("Redes fdgf dfg dfg dfg dfg", "Red", "Sábados 08:00-13:00","20 de Abril, 2025"),
                card_curso_impar("Word I", "WI", "Lunes -viernes 19:00-21:00","20 de Abril, 2025"),
                card_curso("Word II", "WII", "Lunes -viernes 19:00-21:00","20 de Abril, 2025"),



                # card_curso_impar("Python I", "PY", "Lunes -viernes 19:00-21:00","20 de Abril, 2025"),
                # card_curso("Machine Learning", "ML", "Lunes -viernes 19:00-21:00               gsto","20 de Abril, 2025"),
                # card_curso("php mySql", "PHP", "Sábados 08:00-13:00","20 de Abril, 2025"),


        gap="1rem",
        grid_template_columns=[
            "1fr",
            "repeat(1, 1fr)",
            "repeat(2, 1fr)",
            "repeat(2, 1fr)",
            "repeat(3, 1fr)",
            "repeat(3, 1fr)",
            #"repeat(4, 1fr)",
        ],
        width="100%",
    )
def card_curso_impar(titulo:str, sub_titulo: str, horario: str,inicio_clases:str)->rx.Component:
    return rx.card(
        # rx.hstack(
        #         rx.video(url=rx.get_upload_url("video.mp4"),width="200px"),
        #         #rx.image(src="/gif_1.gif",width="300px",border_radius="15px,50px"),
        #     ),
        rx.vstack(
            imagen_16_9_impaar(),
                # rx.inset(
                #     # rx.image(
                #     #     src="/python_I.webp",
                #     #     width="100%",
                #     #     height="auto",
                #     # ),
                # imagen_16_9_impaar(),
                #     side="top",
                #     pb="current",
                # ),
                # rx.text(
                #     sub_titulo,
                # ),

                rx.flex(
                    rx.flex(
                        #rx.avatar(fallback=initials),
                        rx.flex(
                            rx.image(
                                src="/python-svgrepo-com.svg",
                                #width="100%",
                                width="auto",
                                height="50px",
                            ),
                            align_items="center",
                        ),
                        rx.flex(
                            rx.text(titulo, size="5", weight="bold"),
                            rx.text(
                                "2 Semanas 19:00 - 21:00", size="1", color_scheme="gray"
                            ),
                            rx.hstack(
                                rx.text(
                                    "Modalidad:", size="1", color_scheme="gray"
                                ),
                                rx.badge("Presencial", variant="outline",size="1",color_scheme="cyan"),
                                
                            ),
                            direction="column",
                            spacing="1",
                        ),
                        direction="row",
                        align_items="left",
                        spacing="2",
                    ),
                    rx.flex(
                        dialog_mostrar_detalles_curso(titulo,sub_titulo,horario,inicio_clases),
                        #rx.icon(tag="square-arrow-out-up-right"),
                        align_items="center",
                    ),
                justify="between",
                width="100%",
                ),
        # colocar temṕorizador
        #cuenta_regresiva(),
        spacing="2",
        width="100%",
        ),
    ),
def imagen_16_9():
    return rx.aspect_ratio(
        rx.image(
            src="/gif_1.gif",
            width="100%",
            height="100%",
        ),
        ratio=16/9,
    )
def imagen_16_9_impaar():
    return rx.aspect_ratio(
        rx.image(
            src="/python_I.webp",
            width="100%",
            height="100%",
        ),
        ratio=16/9,
    )
def card_curso(titulo:str, sub_titulo: str, horario: str,inicio_clases:str)->rx.Component:
    return rx.card(
        # rx.hstack(
        #         rx.video(url=rx.get_upload_url("video.mp4"),width="200px"),
        #         #rx.image(src="/gif_1.gif",width="300px",border_radius="15px,50px"),
        #     ),
        rx.vstack(
            imagen_16_9(),
                # rx.inset(
                #     # rx.image(
                #     #     src="/gif_1.gif",
                #     #     width="100%",
                #     #     height="auto",
                #     # ),
                #     imagen_16_9(),
                #     side="top",
                #     pb="current",
                # ),
                # rx.text(
                #     sub_titulo,
                # ),

                rx.flex(
                    rx.flex(
                        #rx.avatar(fallback=initials),
                        rx.flex(
                            rx.image(
                                src="/python-svgrepo-com.svg",
                                #width="100%",
                                width="auto",
                                height="50px",
                            ),
                            align_items="center",
                        ),
                        rx.flex(
                            rx.text(titulo, size="5", weight="bold"),
                            rx.text(
                                "4 Sábados 08:00 - 13:00", size="1", color_scheme="gray"
                            ),
                            rx.hstack(
                                rx.text(
                                    "Modalidad:", size="1", color_scheme="gray"
                                ),
                                rx.badge("Presencial", variant="outline",size="1",color_scheme="cyan"),
                                
                            ),
                            
                            direction="column",
                            spacing="1",
                        ),
                        direction="row",
                        align_items="left",
                        spacing="2",
                    ),
                    rx.flex(
                        dialog_mostrar_detalles_curso(titulo,sub_titulo,horario,inicio_clases),
                        #rx.icon(tag="square-arrow-out-up-right"),
                        align_items="center",
                    ),
                justify="between",
                width="100%",
                ),
        # colocar temṕorizador
        #cuenta_regresiva(),
        spacing="2",
        width="100%",
        ),
    ),
def cuenta_regresiva():
    return rx.flex(       
                            rx.flex(
                                rx.avatar(fallback=f"5",size="4"),
                                rx.text(
                                    "Dia(s)", size="1", color_scheme="gray"
                                ),
                                spacing="0",
                                align="center",
                                direction="column",
                            ), 
                            rx.flex(
                                rx.avatar(fallback=f"10",size="4"),
                                rx.text(
                                    "Hora(s)", size="1", color_scheme="gray"
                                ),
                                spacing="0",
                                align="center",
                                direction="column",
                            ), 
                            rx.flex(
                                rx.avatar(fallback=f"42",size="4"),
                                rx.text(
                                    "Minuto(s)", size="1", color_scheme="gray"
                                ),
                                spacing="0",
                                align="center",
                                direction="column",
                            ), 
                            rx.flex(
                                rx.avatar(fallback=f"30",size="4"),
                                rx.text(
                                    "segundo(s)", size="1", color_scheme="gray"
                                ),
                                spacing="0",
                                align="center",
                                direction="column",
                            ), 
                            direction="row",
                            spacing="2",
                    
                    # spacing="1",
                    # align_items="center",
    ),
            
                

def lista_cursos_buscar():
    return rx.center(
        rx.flex(
            rx.hstack(
                card_mostrar_mas_detalle_de_curso_publicado("titulo","sub_titulo","horario","inicio_clases"),
                max_width="900px",
                padding="1.5em",
                border=f"1px solid {rx.color('accent', 7)}",
                border_radius="25px",
                width="100%",
                # justify="center",
                # align="center",
            ),
            rx.flex(
                rx.input(
                    rx.input.slot(
                        rx.icon(tag="search"),
                    ),
                    placeholder="Buscar curso...",
                ),

                rx.flex(
                    
                    rx.badge("Inicia en:", variant="outline",size="3",color_scheme="grass"),
                    cuenta_regresiva(),
                    rx.divider(),
                    rx.badge("(3) Curso(s)", variant="outline",size="1", color_scheme="gray"),
                    # rx.text(
                    #     "(3) cursos", size="1", color_scheme="gray"
                    # ),
                    justify="between",
                    align="center",
                    direction="row",
                    #spacing="3",
                    align_items="center",
                    #align="start",
                    flex_direction=[
                                    "column",
                                    "row",
                                    "row",
                                ],
                                spacing="3",
                                width="100%",
                ),
                grid_cards_cursos(),
                rx.flex(

                    rx.badge("Inicia en:", variant="outline",size="3",color_scheme="amber"),
                    cuenta_regresiva(),
                    rx.divider(),
                    rx.badge("(2) Curso(s)", variant="outline",size="1", color_scheme="gray"),
                    
                    justify="between",
                    align="center",
                    direction="row",
                    #spacing="3",
                    align_items="center",
                    #align="start",
                    flex_direction=[
                                    "column",
                                    "row",
                                    "row",
                                ],
                                spacing="3",
                                width="100%",
                ),
                grid_cards_cursos(),
                direction="column",
                spacing="3",
                justify="center",
                align="center"
            ),
                        
            direction="column",
            spacing="5",
            justify="center",
            align="center"
        ),

        #style={"maxWidth": 600},

    )

def mostrar_cursos_actuales()->rx.Component:
    return rx.vstack(
        lista_cursos_buscar(),
        #grid_cards_cursos(),
        mensaje_registrate(),
    )

def dialog_mostrar_detalles_curso(titulo:str, sub_titulo: str, horario: str,inicio_clases:str)->rx.Component:
    return rx.dialog.root(
    rx.dialog.trigger(rx.button( rx.icon(tag="square-arrow-out-up-right"),variant="ghost")),
    rx.dialog.content(
        rx.flex(
            rx.hstack(
                rx.text(
                        "Curso Vigente", size="1", color_scheme="gray"
                    ),
                rx.spacer(),
                #rx.icon(tag="thumbs-up",color="cyan"),
                #compartir_enlace_dialog(),
                #rx.icon(tag="forward"),
                #rx.icon(tag="ellipsis-vertical"),
                #menu_call_dialog(),
                #rx.text("enu_call_dialog(),"),
                rx.dialog.close(
                    rx.button(rx.icon(tag="x"), size="3",variant="ghost"),
                ),

            ),
            #rx.center(card_detalle_curso(titulo,sub_titulo,horario,inicio_clases),),
            #card_detalle_curso(),

            card_mostrar_mas_detalle_de_curso_publicado(titulo,sub_titulo,horario,inicio_clases),
            acordion_contenido(),
            spacing="3",
            #align="center",
            #justify="center",
            direction="column",
            #spacing="2"
        ),

        max_width="880px",
        padding="1.5em",
        border=f"2px solid {rx.color('accent', 7)}",
        border_radius="25px",
    ),
)
class State(rx.State):
    opcion: str = "video1"

def ver_archivos_multimedia_9_16():
    return rx.vstack(
        rx.cond(
            State.opcion == "video1",
            rx.aspect_ratio(
                rx.video(
                    url=rx.get_upload_url("video.mp4"),
                    width="100%",
                    height="100%",
                ),
                ratio=9 / 16,
            ),
            rx.flex(                
                rx.aspect_ratio(
                    rx.image(
                        #src="/python_I.webp",#fondo_2.jpg
                        src="/fondo_2.jpg",
                        width="100%",
                        height="100%",
                    ),
                    ratio=16/9,
                    #side="bottom",
                ),
                rx.image(
                    src="/python-svgrepo-com.svg",
                    #width="100%",
                    width="auto",
                    height="250px",
                ),
                #align_items="center",
                direction="column",
                spacing="9",
                justify="center",
                align="center",
                height="100%",
                width="100%",
            ),
            
        ),
        width="100%",
        #style={"height": 300},
    )
def segment_control_video_y_portada_curso():
    return rx.vstack(
        rx.segmented_control.root(
                rx.segmented_control.item("1", value="video1"),
                rx.segmented_control.item("2", value="video2"),
                on_change=State.setvar("opcion"),
                value=State.opcion,
                side="bottom",
        ),
        width="360px",
        #height="",
    )


def card_mostrar_mas_detalle_de_curso_publicado(titulo:str, sub_titulo: str, horario: str,inicio_clases:str):
    return rx.flex(
    #rx.flex(
        rx.flex(
            ver_archivos_multimedia_9_16(),
            segment_control_video_y_portada_curso(),

            justify="between",
            direction="column",
            spacing="1",
        ),
        rx.flex(
            rx.hstack(
                cabecera_de_detalle_curso(),
                # width="300px",
                # height="70px",
            ),
            rx.vstack(
                cuerpo_de_detalle_curso(),
                # width="300px",
                # height="200px",
            ),
            rx.hstack(
                pie_de_detalle_de_curso(),
                width="100%",
                # height="50px",
            ),
            width="100%",
            # height="500px",
            justify="between",
            direction="column",
            spacing="1",
        ),
        flex_direction=[
            "column",
            "column",
            "row",
        ],
        spacing="3",
        width="100%",
    ),
#     width="100%",
#     #width="25vw",
# )
def cabecera_de_detalle_curso():
    return rx.card(
        rx.flex(
            rx.flex(
                rx.flex(
                            rx.image(
                                src="/python-svgrepo-com.svg",
                                #width="100%",
                                width="auto",
                                height="50px",
                            ),
                            align_items="center",
                        ),
                rx.flex(
                    rx.text("Machine Learning - Python", size="2", weight="bold"),

                    rx.hstack(
                        rx.text(
                            "Nivel", size="1", color_scheme="gray"
                        ),
                        rx.badge("Avanzado", variant="outline"),
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="2",
            ),
            # rx.flex(
            #     rx.icon(tag="chevron_right"),
            #     align_items="center",
            #     #mas_detalle_del_paquete_elegido
            # ),
            justify="between",
        ),
        width="100%",
    )
from ..views.tabla_curso_publicado import detalle_de_costo_seleccionado,detalle_de_fecha_de_inicio_y_finalizacion,detalle_de_horario_y_laboratorio,detalle_de_Instintucion_seleccionado,detalle_de_instructor_seleccionado,detalle_de_paquete_seleccionado
def cuerpo_de_detalle_curso():
    return rx.scroll_area(
        rx.flex(
            rx.flex(
                rx.heading("Instructor:",size="1",color_scheme="gray"),
                detalle_de_instructor_seleccionado("avatar-child-girl-svgrepo-com.svg","Andrea Ramires Lopez","Microsoft Ofice: Word, Excel"),
                spacing="1",
                direction="column",
            ),
            # rx.flex(
            #     rx.heading("Paquete:",size="1",color_scheme="gray"),
            #     detalle_de_paquete_seleccionado("excel-svgrepo-com.svg","Excel I","Básico"),
            #     spacing="0",
            #     direction="column",
            # ),
            rx.flex(
                rx.heading("Fecha de inicio y duración:",size="1",color_scheme="gray"),
                detalle_de_fecha_de_inicio_y_finalizacion("2","Semanas","2025-02-04","2025-03-04","2"),
                spacing="1",
                direction="column",
            ),
            rx.flex(
                rx.heading("Horario y Laboratorio:",size="1",color_scheme="gray"),
                detalle_de_horario_y_laboratorio("Lasin II","19:00 - 21:00"," Lun-Mar-Mie-Jue-Vie","-16.504726991233877","-68.12968905582053","Lasin, ingreso al monoblock, puerta JJPerez"),
                spacing="1",
                direction="column",
            ),
            rx.flex(
                rx.heading("Costo del curso:",size="1",color_scheme="gray"),
                detalle_de_costo_seleccionado("Bs.","300","Especializacion en Redes"),
                spacing="1",
                direction="column",
            ),
            rx.flex(
                rx.heading("Certificado emitido por:",size="1",color_scheme="gray"),
                detalle_de_Instintucion_seleccionado("LASIN","Laboratorio Superior de Informática - Carrera de Informática - UMSA"),
                spacing="1",
                direction="column",
            ),
            
           
            padding="8px",
            padding_right="20px",
            direction="column",
            spacing="4",

        ),
        type="always",
        scrollbars="vertical",
        style={"height": 500},
        
        # width="300px",
        # height="400px",
        # width="100%",
        # height="100%",
    ),
def pie_de_detalle_de_curso():
    return rx.card(
        rx.flex(
            rx.flex(

                rx.flex(
                    rx.button(rx.icon(tag="heart"), size="3",variant="ghost"),
                    rx.button(rx.icon(tag="message-circle"), size="3",variant="ghost"),
                    rx.button(rx.icon(tag="send"), size="3",variant="ghost"),
                    #rx.button(rx.icon(tag="thumbs-up"), size="3",variant="ghost"),
                    #rx.icon(tag="thumbs-up",color="cyan"),
                    #compartir_enlace_dialog(),
                    #rx.icon(tag="forward"),
                    #rx.icon(tag="ellipsis-vertical"),
                    #menu_call_dialog(),
                    #rx.text("enu_call_dialog(),"),
                    rx.spacer(),
                    #rx.dialog.close(
                        rx.button(rx.icon(tag="bookmark"), size="3",variant="ghost"),
                    #),

                    direction="row",
                    spacing="2",
                    #align_items="left",
                    justify="between",
                    width="100%",
                ),
                rx.text("8 de abril", size="1", color_scheme="gray"),
                rx.flex(
                        rx.link("Entrar", href="/login"),
                        rx.text("para indicar que te gusta o comentar", size="1", color_scheme="gray"),
                        align_items="center",
                        spacing="1"
                ),
                direction="column",
                spacing="1",
                width="100%",
            ),
            # rx.flex(
            #     rx.icon(tag="chevron_right"),
            #     align_items="center",
            #     #mas_detalle_del_paquete_elegido
            # ),
            width="100%",
        ),
        width="100%",
    )
def card_detalle_curso(titulo:str, sub_titulo: str, horario: str,inicio_clases:str)->rx.components:
    return rx.flex(
        rx.flex(
            rx.hstack(
                rx.video(url=rx.get_upload_url("gat_p.mp4"),width="200px"),
                #rx.image(src="/gif_1.gif",width="200px",border_radius="15px,50px"),
            ),

                rx.text(
                   sub_titulo,
                ),
                rx.heading(titulo),
                rx.button("Inscribirse",on_click=rx.redirect("/login")),

            spacing="1",
            align="center",
            justify="center",
            direction="column",
        ),
        rx.flex(
            rx.vstack(
            rx.hstack(
                rx.text(f"Inicio de clases:",color_scheme="gray"),
                rx.text(inicio_clases),
            ),

            # rx.hstack(
            #     rx.heading("Inicia en:",size="2"),
            #         rx.vstack(
            #             rx.badge("20", variant="outline",size="3", color_scheme="gray"),
            #             rx.text("Segundos",size="1"),
            #         spacing="1",
            #         align="center",

            #         ),
            #         rx.vstack(
            #             rx.badge("45", variant="outline",size="3", color_scheme="gray"),
            #             rx.text("Minutos",size="1"),
            #         spacing="1",
            #         align="center",
            #         ),
            #         rx.vstack(
            #             rx.badge("10", variant="outline",size="3", color_scheme="gray"),
            #             rx.text("Hora",size="1"),
            #         spacing="1",
            #         align="center",
            #         ),
            #         rx.vstack(
            #             rx.badge("5", variant="outline",size="3",color_scheme="gray"),
            #             rx.text("Dia(s)",size="1"),
            #         spacing="1",
            #         align="center",
            #         ),

            #     ),
            #     rx.hstack(
            #         rx.text(f"Horario:", color_scheme="gray"),
            #         rx.text(horario),
            #     ),
                rx.hstack(
                    rx.text(f"Horario:", color_scheme="gray"),
                    rx.text(horario),
                ),
                ##
            ),

            spacing="1",
            align="center",
            justify="center",
            direction="column",
        ),

        acordion_contenido(),
        spacing="1",
            align="center",
            justify="center",
            direction="column",
    )

def acordion_contenido()->rx.Component:
    return rx.accordion.root(
    rx.accordion.item(
        header="Contenido del curso",
        content=lista_contenido(),
    ),
    collapsible=True,
    variant="outline",
    orientation="horizontal",
    #width="300px",
    width="100%",

)

def lista_contenido()->rx.Component:
    return rx.list(
        rx.list.item(
            rx.icon("dot", color="green"),
            " The Icon component is used to display an icon from a library of icons. This implementation is based on the Lucide Icons where you can find a list of all available icons.",
        ),
        rx.list.item(
            rx.icon("dot", color="red"),
            " To display an icon, specify the tag prop from the list of available icons. Passing the tag as the first children is also supported and will be assigned to the tag prop.",
        ),
        rx.list.item(
            rx.icon("dot", color="grey"),

            rx.list.ordered(
    rx.list.item("Example 11"),
    rx.list.item("Example 22"),
    rx.list.item("Example 33"),
)
        ),
        list_style_type="none",
    )