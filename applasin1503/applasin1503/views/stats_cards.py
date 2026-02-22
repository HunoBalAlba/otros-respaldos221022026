import reflex as rx
from .. import styles

from reflex.components.radix.themes.base import LiteralAccentColor
from ..backend.panel_administrador_state import PanelAdministradorState
from ..model.detalle_curso_model import DetalleCurso
from ..backend.login_state import LoginState
from .tabla_estudiantes_inscritos import main_table_usuarios_estudiantes,finalizar_curso_dialog

from .card_inscripcion_cursos import contenedor_Cursos

from ..backend.tabla_estudiantes_inscritos_a_un_curso_state import TableEstudianteInscritoState
from ..backend.inscripcion_cursos_state import IncripcionCursosState

################


################################################ es una copia sin separadion de tipos de usuario

def stats_card_admin(
    id_curso:str,
    stat_name: str,
    value: int,
    prev_value: int,
    icon: str,
    icon_color: LiteralAccentColor,
    extra_char: str = "",
    detalle_c:DetalleCurso=DetalleCurso(),
) -> rx.Component:
    # #detalle_cc=PanelAdministradorState.obtener_curso_detalle(id_curso)
    # #detalle_cc=PanelAdministradorState.dic_detalle_curso[id_curso]
    # #paterno=detalle_c.paterno
    # print("************")
    # #print(detalle_cc)
    
    # cadena="hola niño"
    # print(cadena.split()[0])
    # print(cadena.split()[1])
    

    # percentage_change = (
    #     round(((value - prev_value) / prev_value) * 100, 2)
    #     if prev_value != 0
    #     else 0 if value == 0 else float("inf")
    # )
    # change = "increase" if value > prev_value else "decrease"
    # arrow_icon = "trending-up" if value > prev_value else "trending-down"
    # arrow_color = "grass" if value > prev_value else "tomato"
    return rx.cond( PanelAdministradorState.carga_pendiente,
                   rx.fragment(),
                   rx.fragment(
                        rx.cond(
                            True,
                            rx.fragment(
                                  #########################
                                    rx.card(
                                            rx.flex(
                                                rx.flex(
                                                rx.flex(
                                                    #rx.image(src="/logo_i.png", width="80px", height="80px"),
                                                    rx.image(src=rx.get_upload_url(f"{detalle_c.nombre_logo}"), width="100px", height="auto"),
                                                    rx.flex(
                                                        rx.hstack(
                                                            rx.heading(
                                                                f"{detalle_c.titulo}",
                                                                size="6",
                                                                mb="1",
                                                            ),
                                                            rx.text(
                                                                f"{detalle_c.nivel}",
                                                                size="6",
                                                                mb="1",
                                                            )
                                                        ),
                                                        
                                                        rx.text(
                                                                f"Inicio: {detalle_c.fecha_inicio}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                f"Duradcion: {detalle_c.duracion}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                #"ghgh",
                                                                f"Horario: {detalle_c.horario}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                            spacing="1",
                                                            direction="column",
                                                    ),
                                                    spacing='4',
                                                    direction="row",
                                                ),
                                                rx.flex(
                                                    rx.button(rx.icon(tag="notebook-tabs", size=34),),
                                                    rx.text("Contenido",size="1"),
                                                    spacing="1",
                                                            direction="column",
                                                ),
                                                spacing='4',
                                                direction="row",
                                                justify="between",
                                                ),
                                                rx.divider(width="100%"),


                                                agregar_estudiante(),
                                                #rx.button("Agregar Estudiante"),
                                                rx.divider(width="100%"),
                                                #rx.divider(width="300px"),
                                                rx.flex(
                                                    rx.flex(
                                                        rx.badge(
                                                            rx.icon(tag=icon, size=34),
                                                            color_scheme=icon_color,
                                                            radius="full",
                                                            padding="0.7rem",
                                                        ),
                                                        rx.flex(
                                                            rx.heading(
                                                                f"{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}/{detalle_c.cupo}",
                                                                size="6",
                                                                weight="bold",
                                                            ),
                                                            rx.text("Inscritos", size="4", weight="medium"),
                                                            spacing="1",
                                                            height="100%",
                                                            align_items="start",
                                                            width="100%",

                                                            direction="column",
                                                        ),
                                                        spacing='4',
                                                        direction="row",
                                                    ),
                                                    
                                                        rx.flex(
                                                            rx.heading(
                                                                f"{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}",
                                                                size="3",
                                                                weight="bold",
                                                            ),
                                                            rx.text("Deben", size="4", weight="medium"),
                                                            spacing="1",
                                                            #height="100%",
                                                            align_items="center",
                                                            #width="100%",
                                                            direction="column",
                                                        ),
                                                        rx.flex(                        
                                                            #rx.icon(tag="chevron_right",on_click=rx.redirect("https://reflex.dev/")),
                                                            rx.badge(
                                                                mostrar_lista_estudiante_en_el_curso_dialogo_component(id_curso=id_curso,detalle_c=detalle_c),
                                                            ),
                                                            align_items="center",
                                                        ),
                                                        
                                                    
                                                    #height="100%",
                                                    #spacing="4",
                                                    #align="center",
                                                    #width="100%",
                                                    #direction="row",

                                                    justify="between",
                                                ),
                                                rx.divider(width="100%"),
                                                rx.hstack(
                                                    rx.text(
                                                        "Instructor: ",
                                                        size="2",
                                                        color=rx.color("gray", 10),
                                                    ),
                                                    rx.heading(
                                                    
                                                                f"Lic. {detalle_c.nombre_i} {detalle_c.paterno} {detalle_c.materno} - Paralelo: {detalle_c.paralelo}",
                                                                size="1",
                                                                weight="bold",
                                                            ),
                                                    align="center",
                                                    width="100%",
                                                ),
                                                
                                                rx.flex(
                                                            rx.flex(
                                                                rx.heading(
                                                                    f"{extra_char}0",
                                                                    size="3",
                                                                    weight="bold",
                                                                ),
                                                                rx.text("Aprobados", size="4", weight="medium"),
                                                                spacing="1",
                                                                #height="100%",
                                                                #align_items="start",
                                                                #align_items="center",
                                                                #width="100%",

                                                                #direction="row",
                                                                align_items="center",
                                                                #spacing="1",

                                                                direction="column",
                                                                #spacing="1",
                                                            ),
                                                            rx.flex(
                                                                rx.heading(
                                                                    f"{extra_char}{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}",
                                                                    size="3",
                                                                    weight="bold",
                                                                ),
                                                                rx.text("Reprobados", size="4", weight="medium"),
                                                                spacing="1",
                                                                height="100%",
                                                                #align_items="start",
                                                                #align_items="center",
                                                                #width="100%",

                                                                #direction="row",
                                                                #align_items="end",
                                                                #spacing="1",
                                                                align_items="center",
                                                                direction="column",
                                                                #spacing="1",
                                                            ),
                                                            #width="100%",
                                                            #justify="between",
                                                            justify="between",
                                                            #direction="row",
                                                ),
                                                        
                                                    
                                                
                                                # rx.cond(
                                                #     True,
                                                #     rx.hstack(
                                                #         #card_seleccion_de_estudiante(),
                                                #         #mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id=player.id),
                                                #         mostrar_lista_estudiante_en_el_curso_dialogo_component(),
                                                #         as_child=True,
                                                #     ),
                                                #     rx.hstack(
                                                #         acordion_lista_estudiantes(),
                                                        
                                                #         as_child=True,
                                                #     ),
                                                # ),
                                                width="100%",
                                                spacing="1",
                                                direction="column",
                                            ),
                                            #size="1",
                                            size="3",
                                            width="100%",
                                            box_shadow=styles.box_shadow_style,
                                        ),

                                                    #################
                             ),
                        ),
        
                   ),
    )



################# cards para todo publico

#########################################3 card lista de estudiantes de cad curso

def acordion_lista_estudiantes()->rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header="First Item cabecera",
            content=rx.vstack(
                #main_table_usuarios(),
                main_table_usuarios_estudiantes(),
            ),
        ),
        # rx.accordion.item(
        #     header="Third item",
        #     content="The third accordion item's content",
        # ),
        collapsible=True,
        #width="300px",
        variant="outline",
        #orientation="horizontal",
        orientation="vertical",
    )

#def mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id:int)->rx.Component:
def mostrar_lista_estudiante_en_el_curso_dialogo_component(
        id_curso:str,
        detalle_c:DetalleCurso=DetalleCurso()
        )->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.box(
                
                    rx.icon(
                        "users-round",
                        size=28,
                        stroke_width=1.5,
                        cursor="pointer",
                        flex_shrink="0",
                        on_click=TableEstudianteInscritoState.load_entries_detalleEstudianteInscrito(id_curso)
                        #on_click=FormEditUserState.cargar_usuario_editar(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u,f'({LoginState.id_login})'),
                    ),
                    #rx.heading("Lista de Estudiantes "),
            ),
                   
        ),
        rx.dialog.content(
            rx.vstack(
                main_table_usuarios_estudiantes(id_curso=id_curso,detalle_c=detalle_c),
                #rx.button(   "Cerrar Acta"),
                rx.cond(
                    LoginState.tipo_usuario=='d',
                    rx.fragment(
                        finalizar_curso_dialog(id_curso=id_curso),
                    ),
                ),
                
            ),
            
            #main_table_usuarios_estudiantes(id_curso=id_curso,icon=icon,icon_color=icon_color,detalle_c=detalle_c),
           #rx.text(f"{Curso_id}"),
                    #rx.vstack(
                        #rx.dialog.close(
                            #rx.text(f"{Curso_id}"),
                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                            #card_estudiante_incritos(id_c=Curso_id),

                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                        #),
                    #edit_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                    #),
                                    
                                    
            #),
            
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        "Cerrar",
                        color_scheme="gray",
                        variant="soft",
                        #on_click=FormEditUserState.reset_de_atributos,
                    ),
                ),
                #rx.dialog.close(
                    #rx.button("Save"),
                #),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
        ),
        width="200px",
        collapsible=True,
    )

def mas_informacion(
        id_curso:str,
        detalle_c:DetalleCurso=DetalleCurso()
        )->rx.Component:
    #edieditar_user()          player
    #FormEditUserState.editar_user(username)
    return rx.dialog.root(
        rx.dialog.trigger(
             rx.button(
                
                rx.text("Más informacion", size="4"),
                rx.icon("arrow-right-to-line", size=26),
                width="100%",
                cursor="pointer",
            ),
           
        ),
        rx.dialog.content(
            rx.vstack(
                rx.card(
                                            rx.flex(
                                                rx.flex(
                                                rx.flex(
                                                    #rx.image(src="/logo_i.png", width="80px", height="80px"),
                                                    rx.image(src=rx.get_upload_url(f"{detalle_c.nombre_logo}"), width="100px", height="auto"),
                                                    rx.flex(
                                                        rx.hstack(
                                                            rx.heading(
                                                                f"{detalle_c.titulo}",
                                                                size="6",
                                                                mb="1",
                                                            ),
                                                            rx.text(
                                                                f"{detalle_c.nivel}",
                                                                size="6",
                                                                mb="1",
                                                            )
                                                        ),
                                                        
                                                        rx.text(
                                                                f"Inicio: {detalle_c.fecha_inicio}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                f"Duradcion: {detalle_c.duracion}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                #"ghgh",
                                                                f"Horario: {detalle_c.horario}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                            spacing="1",
                                                            direction="column",
                                                    ),
                                                    spacing='4',
                                                    direction="row",
                                                ),
                                                # rx.flex(
                                                #     rx.button(rx.icon(tag="notebook-tabs", size=34),),
                                                #     rx.text("Contenido",size="1"),
                                                #     spacing="1",
                                                #             direction="column",
                                                # ),
                                                spacing='4',
                                                direction="row",
                                                justify="between",
                                                ),
                                                rx.divider(width="100%"),
                                                
                                                #rx.divider(width="100%"),
                                                rx.hstack(
                                                    rx.text(
                                                        "Instructor: ",
                                                        size="2",
                                                        color=rx.color("gray", 10),
                                                    ),
                                                    rx.heading(
                                                    
                                                                f"Lic. {detalle_c.nombre_i} {detalle_c.paterno} {detalle_c.materno} - Paralelo: {detalle_c.paralelo}",
                                                                size="1",
                                                                weight="bold",
                                                            ),
                                                    align="center",
                                                    width="100%",
                                                ),
                                                
                                                
                                                width="100%",
                                                spacing="1",
                                                direction="column",
                                            ),
                                            #size="1",
                                            size="3",
                                            width="100%",
                                            box_shadow=styles.box_shadow_style,
                                        ),
                acordion_contenido_curso(),
            ),
            
            #main_table_usuarios_estudiantes(id_curso=id_curso,icon=icon,icon_color=icon_color,detalle_c=detalle_c),
           #rx.text(f"{Curso_id}"),
                    #rx.vstack(
                        #rx.dialog.close(
                            #rx.text(f"{Curso_id}"),
                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                            #card_estudiante_incritos(id_c=Curso_id),

                            #editar_usuario_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                        #),
                    #edit_form(persona_id,nombre,paterno,materno,ci,username,email,celular,tipo_u),
                    #),
                                    
                                    
            #),
            
            rx.flex(
                rx.dialog.close(
                    rx.button(
                        "Cerrar",
                        color_scheme="gray",
                        variant="soft",
                        #on_click=FormEditUserState.reset_de_atributos,
                    ),
                ),
                #rx.dialog.close(
                    #rx.button("Save"),
                #),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
        ),
        width="200px",
        collapsible=True,
    )


def acordion_contenido_curso()->rx.Component:
     return rx.accordion.root(
    rx.accordion.item(
        header="Contenido Curso",
        content=rx.vstack(
             rx.scroll_area(
        rx.flex(
            rx.text(
                """Three fundamental aspects of typography are legibility, readability, and
                aesthetics. Although in a non-technical sense "legible" and "readable"
                are often used synonymously, typographically they are separate but
                related concepts.""",
                        size="2",
                        trim="both",
                    ),
                    
                ),
                type="always",
                scrollbars="both",
                style={"height": 150},
            ),
            columns="3",
            spacing="2",

        ),
    ),
    collapsible=True,
    variant="soft",
    width="100%",
)


######################### card separadoas que funcionan

def stats_card_todo(
    id_curso:str,
    stat_name: str,
    value: int,
    prev_value: int,
    icon: str,
    icon_color: LiteralAccentColor,
    extra_char: str = "",
    detalle_c:DetalleCurso=DetalleCurso(),
) -> rx.Component:
    # #detalle_cc=PanelAdministradorState.obtener_curso_detalle(id_curso)
    # #detalle_cc=PanelAdministradorState.dic_detalle_curso[id_curso]
    # #paterno=detalle_c.paterno
    # print("************")
    # #print(detalle_cc)
    
    # cadena="hola niño"
    # print(cadena.split()[0])
    # print(cadena.split()[1])
    

    # percentage_change = (
    #     round(((value - prev_value) / prev_value) * 100, 2)
    #     if prev_value != 0
    #     else 0 if value == 0 else float("inf")
    # )
    # change = "increase" if value > prev_value else "decrease"
    # arrow_icon = "trending-up" if value > prev_value else "trending-down"
    # arrow_color = "grass" if value > prev_value else "tomato"
    return rx.cond( PanelAdministradorState.carga_pendiente,
                   rx.fragment(),
                   rx.fragment(
                        rx.cond(
                            True,
                            rx.fragment(
                                  rx.card(
                                        rx.flex(
                                            rx.flex(
                                                rx.flex(
                                                    rx.flex(
                                                        rx.image(src=rx.get_upload_url(f"{detalle_c.nombre_logo}"), width="auto", height="100px"),
                                                    ),
                                                    #rx.image(src="/logo_i.png", width="80px", height="80px"),
                                                    
                                                    rx.flex(
                                                        rx.flex(
                                                            rx.heading(
                                                                f"{detalle_c.titulo}",
                                                                size="6",
                                                                mb="1",
                                                            ),
                                                            rx.text(
                                                                f"{detalle_c.nivel}",
                                                                size="3",
                                                                mb="1",
                                                            ),
                                                            width="100%",
                                                            spacing='1',
                                                            align="center",
                                                            justify="center",
                                                            direction="column",
                                                        ),
                                                        rx.divider(width="100%"),
                                                        rx.text(
                                                                f"Duradcion: {detalle_c.duracion}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                #"ghgh",
                                                                f"Horario: {detalle_c.horario}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                            spacing='1',
                                                            align="center",
                                                            justify="center",
                                                            direction="column",
                                                    ),
                                                    
                                                    spacing='4',
                                                    align="center",
                                                    justify="center",
                                                    direction="column",
                                                ),
                                                align="center",
                                                justify="center",
                                                #justify="between",
                                            ),
                                            rx.divider(width="100%"),
                                            rx.text("Inicia en :"),
                                            rx.flex(
                                                
                                                rx.hstack(rx.heading("2"),rx.text("días")),
                                                rx.hstack(rx.heading(" 10"),rx.text("Horas")),
                                                rx.hstack(rx.heading(" 22"),rx.text("Minutos")),
                                                rx.hstack(rx.heading(" 2"),rx.text("Segundos")),
                                                spacing="2",
                                                flex_wrap="wrap",
                                            ),
                                            
                                            width="100%",
                                            spacing="1",
                                            direction="column",
                                        ),
                                        mas_informacion(id_curso=id_curso,detalle_c=detalle_c),
                                        #size="1",
                                        size="3",
                                        width="100%",
                                        box_shadow=styles.box_shadow_style,

                                    ),
                            ),
                            
                        ),
        
                   ),
    )

##################################################333333                      cards para docente

def stats_card_instructor(
    id_curso:str,
    stat_name: str,
    value: int,
    prev_value: int,
    icon: str,
    icon_color: LiteralAccentColor,
    extra_char: str = "",
    detalle_c:DetalleCurso=DetalleCurso(),
) -> rx.Component:
    # #detalle_cc=PanelAdministradorState.obtener_curso_detalle(id_curso)
    # #detalle_cc=PanelAdministradorState.dic_detalle_curso[id_curso]
    # #paterno=detalle_c.paterno
    # print("************")
    # #print(detalle_cc)
    
    # cadena="hola niño"
    # print(cadena.split()[0])
    # print(cadena.split()[1])
    

    # percentage_change = (
    #     round(((value - prev_value) / prev_value) * 100, 2)
    #     if prev_value != 0
    #     else 0 if value == 0 else float("inf")
    # )
    # change = "increase" if value > prev_value else "decrease"
    # arrow_icon = "trending-up" if value > prev_value else "trending-down"
    # arrow_color = "grass" if value > prev_value else "tomato"
    return rx.cond( PanelAdministradorState.carga_pendiente,
                   rx.fragment(),
                   rx.fragment(
                        rx.cond(
                            True,
                            rx.fragment(
                                  #########################
                                    rx.card(
                                            rx.flex(
                                                rx.flex(
                                                rx.flex(
                                                    #rx.image(src="/logo_i.png", width="80px", height="80px"),
                                                    rx.image(src=rx.get_upload_url(f"{detalle_c.nombre_logo}"), width="100px", height="auto"),
                                                    rx.flex(
                                                        rx.hstack(
                                                            rx.heading(
                                                                f"{detalle_c.titulo}",
                                                                size="6",
                                                                mb="1",
                                                            ),
                                                            rx.text(
                                                                f"{detalle_c.nivel}",
                                                                size="6",
                                                                mb="1",
                                                            )
                                                        ),
                                                        
                                                        rx.text(
                                                                f"Inicio: {detalle_c.fecha_inicio}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                f"Duradcion: {detalle_c.duracion}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                #"ghgh",
                                                                f"Horario: {detalle_c.horario}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                            spacing="1",
                                                            direction="column",
                                                    ),
                                                    spacing='4',
                                                    direction="row",
                                                ),
                                                rx.flex(
                                                    rx.button(rx.icon(tag="notebook-tabs", size=34),),
                                                    rx.text("Contenido",size="1"),
                                                    spacing="1",
                                                            direction="column",
                                                ),
                                                spacing='4',
                                                direction="row",
                                                justify="between",
                                                ),
                                                rx.divider(width="100%"),
                                                # rx.button("Agregar Estudiante"),
                                                # rx.divider(width="100%"),
                                                #rx.divider(width="300px"),
                                                rx.flex(
                                                    rx.flex(
                                                        rx.badge(
                                                            rx.icon(tag=icon, size=34),
                                                            color_scheme=icon_color,
                                                            radius="full",
                                                            padding="0.7rem",
                                                        ),
                                                        rx.flex(
                                                            rx.heading(
                                                                f"{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}/{detalle_c.cupo}",
                                                                size="6",
                                                                weight="bold",
                                                            ),
                                                            rx.text("Inscritos", size="4", weight="medium"),
                                                            spacing="1",
                                                            height="100%",
                                                            align_items="start",
                                                            width="100%",

                                                            direction="column",
                                                        ),
                                                        spacing='4',
                                                        direction="row",
                                                    ),
                                                    
                                                        # rx.flex(
                                                        #     rx.heading(
                                                        #         f"{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length()}",
                                                        #         size="3",
                                                        #         weight="bold",
                                                        #     ),
                                                        #     rx.text("Deben", size="4", weight="medium"),
                                                        #     spacing="1",
                                                        #     #height="100%",
                                                        #     align_items="center",
                                                        #     #width="100%",
                                                        #     direction="column",
                                                        # ),
                                                        rx.flex(                        
                                                            #rx.icon(tag="chevron_right",on_click=rx.redirect("https://reflex.dev/")),
                                                            rx.badge(
                                                                mostrar_lista_estudiante_en_el_curso_dialogo_component(id_curso=id_curso,detalle_c=detalle_c),
                                                            ),
                                                            align_items="center",
                                                        ),
                                                        
                                                    
                                                    #height="100%",
                                                    #spacing="4",
                                                    #align="center",
                                                    #width="100%",
                                                    #direction="row",

                                                    justify="between",
                                                ),
                                                rx.divider(width="100%"),
                                                rx.hstack(
                                                    rx.text(
                                                        "Instructor: ",
                                                        size="2",
                                                        color=rx.color("gray", 10),
                                                    ),
                                                    rx.heading(
                                                    
                                                                f"Lic. {detalle_c.nombre_i} {detalle_c.paterno} {detalle_c.materno} - Paralelo: {detalle_c.paralelo}",
                                                                size="1",
                                                                weight="bold",
                                                            ),
                                                    align="center",
                                                    width="100%",
                                                ),
                                                
                                                rx.flex(
                                                            rx.flex(
                                                                rx.heading(
                                                                    f"{extra_char}0",
                                                                    size="3",
                                                                    weight="bold",
                                                                ),
                                                                rx.text("Aprobados", size="4", weight="medium"),
                                                                spacing="1",
                                                                #height="100%",
                                                                #align_items="start",
                                                                #align_items="center",
                                                                #width="100%",

                                                                #direction="row",
                                                                align_items="center",
                                                                #spacing="1",

                                                                direction="column",
                                                                #spacing="1",
                                                            ),
                                                            rx.flex(
                                                                rx.heading(
                                                                    f"{extra_char}{PanelAdministradorState.dic_cursos_con_estudiante[id_curso].length():,}",
                                                                    size="3",
                                                                    weight="bold",
                                                                ),
                                                                rx.text("Reprobados", size="4", weight="medium"),
                                                                spacing="1",
                                                                height="100%",
                                                                #align_items="start",
                                                                #align_items="center",
                                                                #width="100%",

                                                                #direction="row",
                                                                #align_items="end",
                                                                #spacing="1",
                                                                align_items="center",
                                                                direction="column",
                                                                #spacing="1",
                                                            ),
                                                            #width="100%",
                                                            #justify="between",
                                                            justify="between",
                                                            #direction="row",
                                                ),
                                                        
                                                    
                                                
                                                # rx.cond(
                                                #     True,
                                                #     rx.hstack(
                                                #         #card_seleccion_de_estudiante(),
                                                #         #mostrar_lista_estudiante_en_el_curso_dialogo_component(Curso_id=player.id),
                                                #         mostrar_lista_estudiante_en_el_curso_dialogo_component(),
                                                #         as_child=True,
                                                #     ),
                                                #     rx.hstack(
                                                #         acordion_lista_estudiantes(),
                                                        
                                                #         as_child=True,
                                                #     ),
                                                # ),
                                                width="100%",
                                                spacing="1",
                                                direction="column",
                                            ),
                                            #size="1",
                                            size="3",
                                            width="100%",
                                            box_shadow=styles.box_shadow_style,
                                        ),

                                                    #################
                             ),
                        ),
        
                   ),
    )

###################################### card para estudiante

def stats_card_estudiante(
    id_curso:str,
    stat_name: str,
    value: int,
    prev_value: int,
    icon: str,
    icon_color: LiteralAccentColor,
    extra_char: str = "",
    detalle_c:DetalleCurso=DetalleCurso(),
) -> rx.Component:
    # #detalle_cc=PanelAdministradorState.obtener_curso_detalle(id_curso)
    # #detalle_cc=PanelAdministradorState.dic_detalle_curso[id_curso]
    # #paterno=detalle_c.paterno
    # print("************")
    # #print(detalle_cc)
    
    # cadena="hola niño"
    # print(cadena.split()[0])
    # print(cadena.split()[1])
    

    # percentage_change = (
    #     round(((value - prev_value) / prev_value) * 100, 2)
    #     if prev_value != 0
    #     else 0 if value == 0 else float("inf")
    # )
    # change = "increase" if value > prev_value else "decrease"
    # arrow_icon = "trending-up" if value > prev_value else "trending-down"
    # arrow_color = "grass" if value > prev_value else "tomato"
    return rx.cond( PanelAdministradorState.carga_pendiente,
                   rx.fragment(),
                   rx.fragment(
                        rx.cond(
                            True,
                            rx.fragment(
                                  rx.card(
                                        rx.flex(
                                            rx.flex(
                                                rx.flex(
                                                    rx.flex(
                                                        rx.image(src=rx.get_upload_url(f"{detalle_c.nombre_logo}"), width="auto", height="100px"),
                                                    ),
                                                    #rx.image(src="/logo_i.png", width="80px", height="80px"),
                                                    
                                                    rx.flex(
                                                        rx.flex(
                                                            rx.heading(
                                                                f"{detalle_c.titulo}",
                                                                size="6",
                                                                mb="1",
                                                            ),
                                                            rx.text(
                                                                f"{detalle_c.nivel}",
                                                                size="3",
                                                                mb="1",
                                                            ),
                                                            width="100%",
                                                            spacing='1',
                                                            align="center",
                                                            justify="center",
                                                            direction="column",
                                                        ),
                                                        rx.divider(width="100%"),
                                                        
                                                        rx.text(
                                                                f"Duradcion: {detalle_c.duracion}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                        rx.text(
                                                                #"ghgh",
                                                                f"Horario: {detalle_c.horario}",
                                                                size="1",
                                                                color=rx.color("gray", 10),
                                                            ),
                                                            spacing='1',
                                                            align="center",
                                                            justify="center",
                                                            direction="column",
                                                    ),
                                                    
                                                    spacing='4',
                                                    align="center",
                                                    justify="center",
                                                    direction="column",
                                                ),
                                                align="center",
                                                justify="center",
                                                #justify="between",
                                            ),
                                            rx.divider(width="100%"),
                                            reservar_curso(),
                                            rx.divider(width="100%"),
                                            rx.text("Inicia en :"),
                                            rx.flex(
                                                
                                                rx.hstack(rx.heading("2"),rx.text("días")),
                                                rx.hstack(rx.heading(" 10"),rx.text("Horas")),
                                                rx.hstack(rx.heading(" 22"),rx.text("Minutos")),
                                                rx.hstack(rx.heading(" 2"),rx.text("Segundos")),
                                                spacing="2",
                                                flex_wrap="wrap",
                                            ),
                                            
                                            width="100%",
                                            spacing="1",
                                            direction="column",
                                        ),
                                        
                                        mas_informacion(id_curso=id_curso,detalle_c=detalle_c),
                                        #size="1",
                                        size="3",
                                        width="100%",
                                        box_shadow=styles.box_shadow_style,

                                    ),
                            ),
                            
                        ),
        
                   ),
    )


#############
def reservar_curso()->rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.trigger(
            rx.button("Reservar Cupo", color_scheme="jade"),
        ),
        rx.alert_dialog.content(
            rx.alert_dialog.title("Reservar Cupo"),
            rx.alert_dialog.description(
                "Está seguro de reservar un cupo en el Curso ... ?.  Se debe cancelar por el el costo del Curso, si no lo hace dentro los 48 horas, y si no se completa el pago, se revertira la reserva de cupo",
                size="2",
            ),
            rx.flex(
                rx.alert_dialog.cancel(
                    rx.button(
                        "Cancel",
                        variant="soft",
                        color_scheme="gray",
                    ),
                ),
                rx.alert_dialog.action(
                    rx.button(
                        "Reservar",
                        color_scheme="jade",
                        variant="solid",
                    ),
                ),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
            style={"max_width": 450},
        ),
    )

#####
def agregar_estudiante()->rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.trigger(
            rx.button("Agregar Estudiante", color_scheme="jade"),
            #rx.button("Agregar Estudiante", color_scheme="jade",on_click=IncripcionCursosState.reset_atributos),
        ),
        rx.alert_dialog.content(
            rx.alert_dialog.title("Agregar Estudiante"),
            rx.alert_dialog.description(
                # "Está seguro de reservar un cupo en el Curso ... ?.  Se debe cancelar por el el costo del Curso, si no lo hace dentro los 48 horas, y si no se completa el pago, se revertira la reserva de cupo",
                # size="2",
                #rx.fragment(
                    contenedor_Cursos(),
                #),
            ),
            rx.flex(
                rx.alert_dialog.cancel(
                    rx.button(
                        "Cancel",
                        variant="soft",
                        color_scheme="gray",
                    ),
                ),
                # rx.alert_dialog.action(
                #     rx.button(
                #         "Agregar",
                #         color_scheme="jade",
                #         variant="solid",
                #     ),
                # ),
                spacing="3",
                margin_top="16px",
                justify="end",
            ),
            style={"max_width": 450},
        ),
    )