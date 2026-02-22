import reflex as rx


#from ..backend.backend_paquete import Paquete,CursoPublicadoState
from ..components.form_field import form_field,form_field_variables_con_estados
from ..components.gender_badges import gender_badge
from uuid import UUID, uuid4
from ..backend.backend_curso_publicado import CursoPublicado,CursoPublicadoState
from ..views.tabla_multimedia_archivo import _add_archivos_button

#from ..models.modelos_join import CursoPublicado

def _header_cell(text: str, icon: str) -> rx.Component:
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            spacing="2",
        ),
    )

# def obtener_id_str(id_archivo:UUID)->str:
#     return str(id_archivo)
def _show_cursos_publicados(curso_publicado_: CursoPublicado, index: int) -> rx.Component:
    bg_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 1),
        rx.color("accent", 2),
    )
    hover_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 3),
        rx.color("accent", 3),
    )
    #id_str_paquete=obtener_id_str(curso_publicado_.id)#.to(str),
    #nombre_archivo_logo="./unnamed.png"
    # for archivo_ in CursoPublicadoState.paquetes_y_sus_archivos.get(id_str_paquete):
    #     if archivo_.tipo_uso_archivo=="logo":
    #         nombre_archivo_logo=f"./{archivo_.nombre}.{archivo_.extencion}" "" if default_value is None else default_value,
    # nombre_archivo_logo= curso_publicado_.nombre_archivo_logo
    # nombre_archivo_portada=curso_publicado_.nombre_archivo_img_portada
    # nombre_archivo_contenido=curso_publicado_.nombre_archivo_contenido
    # nombre_archivo_video=curso_publicado_.nombre_archivo_video

    return rx.table.row(
        rx.table.row_header_cell(f"{curso_publicado_.modalidad} "),
        rx.table.cell(curso_publicado_.fecha_inicio),
        rx.table.cell(curso_publicado_.fecha_conclucion),
        
        # rx.table.cell(curso_publicado_.height), rx.video(url=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),width="auto",height="200px"),
        # rx.table.cell(curso_publicado_.weight), src="/pdf-svgrepo-com.svg",    width="auto",height="80px",
        # rx.table.cell(curso_publicado_.college),
        # rx.table.cell(curso_publicado_.salary),
        rx.table.cell(
            rx.hstack(
                # rx.cond(
                #     (LaboratorioState.current_user.id == user.id),
                #     rx.button(
                #         rx.icon("mail-plus", size=22),
                #         rx.text("Generate Email", size="3"),
                #         color_scheme="blue",
                #         on_click=LaboratorioState.generate_email(user),
                #         loading=LaboratorioState.gen_response,
                #     ),
                #     rx.button(
                #         rx.icon("mail-plus", size=22),
                #         rx.text("Generate Email", size="3"),
                #         color_scheme="blue",
                #         on_click=LaboratorioState.generate_email(user),
                #         disabled=LaboratorioState.gen_response,
                #     ),
                # ),
                #_update_archivo__dialog(curso_publicado_),


                # # _update_curso_publicado__dialog(curso_publicado_),
                # # rx.cond(
                # #     True,#curso_publicado_.esta_usado==False,
                # #     rx.fragment(
                # #         _delete_curso_publicado__dialog(curso_publicado_),
                # #     ),
                # #     #rx.text("gato")
                    
                # ),
                

                
                # rx.icon_button(
                #     rx.icon("trash-2", size=22),
                #     on_click=lambda: LaboratorioState.delete_customer(user.id),
                #     size="2",
                #     variant="solid",
                #     color_scheme="red",
                # ),
                min_width="max-content",
            ),
        ),
        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )
#######################################################################


def _add_curso_publicado_button() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=26),
                rx.text("Nueva Publicacion de Curso ", size="4", display=["none", "none", "block"]),
                size="3",
                #on_click=CursoPublicadoState.vaciar_listas_de_archivos_elegidos
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="boxes", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Publicacion de cursos",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Fill the form with the Curso  publicado info",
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
                    rx.flex(
                        rx.hstack(
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("contact-round", size=16, stroke_width=1.5),
                                        rx.text("Instructor"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.spacer(),
                                    mostrar_y_elegir_instructor(),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                detalle_de_instructor_seleccionado("avatar-svgrepo-com (3).svg","José Luis Ramos","Python, Machine Learning"),
                                #rx.card(rx.heading("Seleccione Un Instructor fsdasdf zsd fsdf sdf",color_scheme="blue",), size="1"),
                                #rx.text("Seleccione Un Instructor fsdasdf zsd fsdf sdf",color_scheme="blue",),
                                #rx.badge(rx.text("Seleccione Un Instructor fsdasdf zsd fsdf sdf"), variant="outline"),
                                spacing="1",
                                width="100%",
                            ),
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("album", size=16, stroke_width=1.5),
                                        rx.text("Paquete"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.spacer(),
                                    mostrar_y_elegir_paquete(),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                detalle_de_paquete_seleccionado("android-color-svgrepo-com.svg","Machine Learning - Python","Medio"),
                                #rx.badge("Seleccione Un Paquete", variant="outline"),
                                spacing="1",
                                width="100%",
                            ),
                            flex_direction=[
                                "column",
                                "row",
                                "row",
                            ],
                            spacing="3",
                            width="100%",
                        ),
                        rx.vstack(
                            rx.hstack(
                                rx.vstack(
                                        form_field_variables_con_estados(
                                        "Fecha de inicio",
                                        "fecha de hoy",
                                        "date", 
                                        "fecha_inicio",
                                        "book-type",
                                        CursoPublicadoState.set_fecha_ini#.to(str),
                                    ),
                                    width="100%",
                                ),
                                rx.vstack(
                                    rx.hstack(
                                        rx.icon("blocks", size=16, stroke_width=1.5),
                                        rx.text("Duracion"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.hstack(
                                        rx.select(
                                            CursoPublicadoState.LISTA_DURACION_NUMEROS,
                                            placeholder="0",
                                            #width="100%",
                                            value=CursoPublicadoState.duracion_numeros,
                                            on_change=CursoPublicadoState.set_duracion_num
                                        
                                        ),
                                        rx.select(
                                            CursoPublicadoState.LISTA_DURACION_UNIDADES,
                                            placeholder="0",
                                            #width="100%",
                                            value=CursoPublicadoState.duracion_unidades,
                                            on_change=CursoPublicadoState.set_duracion_uni
                                        
                                        ),
                                        spacing="1",
                                        width="100%",
                                    ),
                                    spacing="1",
                                    width="100%",
                                ),
                                
                                flex_direction=[
                                    "column",
                                    "row",
                                    "row",
                                ],
                                spacing="3",
                                width="100%",
                            ),
                            detalle_de_fecha_de_inicio_y_finalizacion(CursoPublicadoState.duracion_numeros,CursoPublicadoState.duracion_unidades,CursoPublicadoState.fecha_inicio,CursoPublicadoState.fecha_conclucion,CursoPublicadoState.horas_por_dia),
                        ),
                        rx.hstack(
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("contact-round", size=16, stroke_width=1.5),
                                        rx.text("Horario y Laboratorio"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.spacer(),
                                    mostrar_y_elegir_horario_y_laboratorio(),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                detalle_de_horario_y_laboratorio("Lasin I","19:00 - 21:00","Lun-Mar-Mie-Jue-Vie","-16.504726991233877","-68.12968905582053","UMSA, Carrera de Informatica, auditorio piso 6"),
                                #rx.badge("Seleccione Un Instructor", variant="outline"),
                                width="100%",
                                spacing="1",
                            ),
                            # rx.vstack(
                            #     rx.flex(
                            #         rx.hstack(
                            #             rx.icon("album", size=16, stroke_width=1.5),
                            #             rx.text("Costo"),
                            #             align="center",
                            #             spacing="2",
                            #         ),
                            #         rx.spacer(),
                            #         mostrar_y_elegir_costo_del_curso(),
                                                    
                            #         direction="row",
                            #         spacing="1",
                            #         width="100%",
                            #     ),
                            #     rx.badge("Costo por defecto: 230 Bs.", variant="outline"),
                            #     width="100%",
                            # ),
                            # flex_direction=[
                            #     "column",
                            #     "row",
                            #     "row",
                            # ],
                            spacing="3",
                            width="100%",
                        ),
                        rx.divider(size="4"),
                        rx.hstack(
                            rx.vstack(
                                rx.hstack(
                                    rx.icon("blocks", size=16, stroke_width=1.5),
                                    rx.text("Modalidad"),
                                    align="center",
                                    spacing="2",
                                ),
                                rx.select(
                                    CursoPublicadoState.LISTA_MODALIDAD,
                                    placeholder="Seleccione Modalidad",
                                    width="100%",
                                    value=CursoPublicadoState.modalidad,
                                    on_change=CursoPublicadoState.set_modalidad
                                
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            rx.vstack(
                                rx.hstack(
                                    rx.icon("blocks", size=16, stroke_width=1.5),
                                    rx.text("Paralelo"),
                                    align="center",
                                    spacing="2",
                                ),
                                rx.select(
                                    CursoPublicadoState.LISTA_PARALELO,
                                    placeholder="Seleccione Paralelo",
                                    width="100%",
                                    value=CursoPublicadoState.paralelo,
                                    on_change=CursoPublicadoState.set_paralelo
                                
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            flex_direction=[
                                "column",
                                "row",
                                "row",
                            ],
                            spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("album", size=16, stroke_width=1.5),
                                        rx.text("Costo"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.spacer(),
                                    mostrar_y_elegir_costo_del_curso(),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                detalle_de_costo_seleccionado("Bs.","230","Costo por defecto"),
                                #rx.badge("Costo por defecto: 230 Bs.", variant="outline"),
                                width="100%",
                                spacing="1",
                            ),
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Institucion"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.spacer(),
                                    mostrar_y_elegir_institucion(),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                detalle_de_Instintucion_seleccionado("LASIN","Laboratorio Superior de Informática"),
                                #rx.badge("LASIN - Laboratorio Superior de Informática", variant="outline"),
                                width="100%",
                                spacing="1",
                            ),
                            
                            flex_direction=[
                                "column",
                                "row",
                                "row",
                            ],
                            spacing="3",
                            width="100%",
                        ),
                        
                        rx.hstack(
                            
                            # rx.vstack(
                            #     rx.flex(
                            #         rx.hstack(
                            #             rx.icon("album", size=16, stroke_width=1.5),
                            #             rx.text("Costo"),
                            #             align="center",
                            #             spacing="2",
                            #         ),
                            #         rx.spacer(),
                            #         mostrar_y_elegir_costo_del_curso(),
                                                    
                            #         direction="row",
                            #         spacing="1",
                            #         width="100%",
                            #     ),
                            #     rx.badge("Costo por defecto: 230 Bs.", variant="outline"),
                            #     width="100%",
                            # ),
                            rx.vstack(
                                form_field_variables_con_estados(
                                    "Descripcion del Curso a publicar",
                                    "Opcional",
                                    "text", 
                                    "descripcion",
                                    "book-type",
                                    CursoPublicadoState.set_descripcion
                                ),
                                width="100%",
                            ),
                            flex_direction=[
                                "column",
                                "row",
                                "row",
                            ],
                            spacing="3",
                            width="100%",
                        ),
                        #form_field_variables_con_estados
                        
                        # rx.hstack(
                        #     rx.vstack(
                        #         rx.flex(
                        #             rx.hstack(
                        #                 rx.icon("book-type", size=16, stroke_width=1.5),
                        #                 rx.text("Documento"),
                        #                 align="center",
                        #                 spacing="2",
                        #             ),
                        #             mostrar_y_elegir_archivo_curso_publicado__dialog("documento"),
                                                    
                        #             direction="row",
                        #             spacing="1",
                        #             width="100%",
                        #         ),
                        #         mostrar_imagen_seleccionado_contenido(),
                        #         width="100%",
                        #     ),
                        #     rx.vstack(
                        #         rx.flex(
                        #             rx.hstack(
                        #                 rx.icon("book-type", size=16, stroke_width=1.5),
                        #                 rx.text("Video"),
                        #                 align="center",
                        #                 spacing="2",
                        #             ),
                        #             mostrar_y_elegir_archivo_curso_publicado__dialog("video"),
                                                    
                        #             direction="row",
                        #             spacing="1",
                        #             width="100%",
                        #         ),
                        #         mostrar_imagen_seleccionado_video(),
                        #         width="100%",
                        #     ),
                        #     flex_direction=[
                        #         "column",
                        #         "row",
                        #         "row",
                        #     ],
                        #     spacing="3",
                        #     width="100%",
                        # ),

                        width="100%",
                        direction="column",
                        spacing="3",
                    ),
               
                    rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        #rx.form.submit(
                        rx.dialog.close(
                                rx.button(
                                    "Agregar Paquete ",
                                    #disabled=CursoPublicadoState.validar_cambios_atributos,
                                    on_click=CursoPublicadoState.add_curso_to_db
                                    ),
                            ),
                            #as_child=True,
                        #),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                   
                width="100%",
                direction="column",
                spacing="4",
            ),
            width="100%",
            max_width="750px",
            justify=["end", "end", "start"],
            padding="1.5em",
            border=f"2.5px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )


def _update_curso_publicado__dialog(curso_publicado_):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("square-pen", size=22),
                color_scheme="green",
                size="2",
                variant="outline",
                #on_click=lambda: CursoPublicadoState.get_paquete(curso_publicado_),
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="blocks", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Editar Paquete",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Editar Paquete info",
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
            # rx.flex(
            #         rx.flex(
            #             rx.hstack(
            #                 # Name
            #                 form_field_variables_con_estados(
            #                     "Título",
            #                     "Python I",
            #                     "text",
            #                     "titulo",
            #                     "box",
            #                     CursoPublicadoState.set_titulo,
            #                     default_value=curso_publicado_.titulo
            #                 ),
            #                 # Location
            #                 rx.vstack(
            #                     rx.hstack(
            #                         rx.icon("blocks", size=16, stroke_width=1.5),
            #                         rx.text("Nivel de paquete"),
            #                         align="center",
            #                         spacing="2",
            #                     ),
            #                     rx.select(
            #                         CursoPublicadoState.LISTA_NIVELES,
            #                         placeholder="Seleccione Nivel",
            #                         width="100%",
            #                         value=CursoPublicadoState.nivel,
            #                         on_change=CursoPublicadoState.set_nivel,
            #                         default_value=curso_publicado_.nivel
            #                     ),
            #                     width="100%",
            #                 ),
            #                 flex_direction=[
            #                     "column",
            #                     "row",
            #                     "row",
            #                 ],
            #                 spacing="3",
            #                 width="100%",
            #             ),
            #             rx.vstack(
                           
            #                 form_field_variables_con_estados(
            #                     "Descripcion del paquete",
            #                     "Opcional",
            #                     "text", 
            #                     "descripcion",
            #                     "book-type",
            #                     CursoPublicadoState.set_descripcion,
            #                     default_value=curso_publicado_.descripcion
            #                 ),
            #                 #spacing="3",
            #                 width="100%",
            #             ),
            #             rx.hstack(
            #                 rx.vstack(
            #                     rx.flex(
            #                         rx.hstack(
            #                             rx.icon("book-type", size=16, stroke_width=1.5),
            #                             rx.text("Logo"),
            #                             align="center",
            #                             spacing="2",
            #                         ),
            #                         mostrar_y_elegir_archivo_curso_publicado__dialog("logo"),
                                                    
            #                         direction="row",
            #                         spacing="1",
            #                         width="100%",
            #                     ),
            #                     mostrar_imagen_seleccionado_logo(),
            #                     width="100%",
            #                 ),
            #                 rx.vstack(
            #                     rx.flex(
            #                         rx.hstack(
            #                             rx.icon("book-type", size=16, stroke_width=1.5),
            #                             rx.text("Portada"),
            #                             align="center",
            #                             spacing="2",
            #                         ),
            #                         rx.divider(),
            #                         mostrar_y_elegir_archivo_curso_publicado__dialog("portada"),
                                                    
            #                         direction="row",
            #                         spacing="1",
            #                         width="100%",
            #                     ),
            #                     mostrar_imagen_seleccionado_portada(),
            #                     width="100%",
            #                 ),
            #                 flex_direction=[
            #                     "column",
            #                     "row",
            #                     "row",
            #                 ],
            #                 spacing="3",
            #                 width="100%",
            #             ),
                        
            #             rx.hstack(
            #                 rx.vstack(
            #                     rx.flex(
            #                         rx.hstack(
            #                             rx.icon("book-type", size=16, stroke_width=1.5),
            #                             rx.text("Documento"),
            #                             align="center",
            #                             spacing="2",
            #                         ),
            #                         mostrar_y_elegir_archivo_curso_publicado__dialog("documento"),
                                                    
            #                         direction="row",
            #                         spacing="1",
            #                         width="100%",
            #                     ),
            #                     mostrar_imagen_seleccionado_contenido(),
            #                     width="100%",
            #                 ),
            #                 rx.vstack(
            #                     rx.flex(
            #                         rx.hstack(
            #                             rx.icon("book-type", size=16, stroke_width=1.5),
            #                             rx.text("Video"),
            #                             align="center",
            #                             spacing="2",
            #                         ),
            #                         mostrar_y_elegir_archivo_curso_publicado__dialog("video"),
                                                    
            #                         direction="row",
            #                         spacing="1",
            #                         width="100%",
            #                     ),
            #                     mostrar_imagen_seleccionado_video(),
            #                     width="100%",
            #                 ),
            #                 flex_direction=[
            #                     "column",
            #                     "row",
            #                     "row",
            #                 ],
            #                 spacing="3",
            #                 width="100%",
            #             ),

            #             width="100%",
            #             direction="column",
            #             spacing="3",
            #         ),
               
            #         rx.flex(
            #             rx.dialog.close(
            #                 rx.button(
            #                     "Cancel",
            #                     variant="soft",
            #                     color_scheme="gray",
            #                 ),
            #             ),
            #             #rx.form.submit(
            #             rx.dialog.close(
            #                     rx.button(
            #                         "Actualizar Paquete ",
            #                         disabled=CursoPublicadoState.validar_cambios_atributos,
            #                         on_click=CursoPublicadoState.update_curso_publicado_to_db
            #                     ),    
            #                 ),
            #                 #as_child=True,
            #             #),
            #             padding_top="2em",
            #             spacing="3",
            #             mt="4",
            #             justify="end",
            #         ),
                   
            #     width="100%",
            #     direction="column",
            #     spacing="4",
            # ),
            # rx.flex(
            #     rx.form.root(
            #         # rx.flex(
            #         #     rx.hstack(
            #         #         # Name
            #         #         form_field(
            #         #             "Título",
            #         #             "Nombre del Paquete",
            #         #             "text",
            #         #             "titulo",
            #         #             "blocks",
            #         #             curso_publicado_.titulo
            #         #         ),
            #         #         # Location
            #         #         form_field(
            #         #             "Nivel",
            #         #             "Nivel de Paquete",
            #         #             "text",
            #         #             "nivel",
            #         #             "blocks",
            #         #             curso_publicado_.nivel
            #         #         ),
            #         #         flex_direction=[
            #         #             "column",
            #         #             "row",
            #         #             "row",
            #         #         ],
            #         #         spacing="3",
            #         #         width="100%",
            #         #     ),
                        
            #         #     rx.hstack(
            #         #         # # Name
            #         #         # form_field(
            #         #         #     "Correo electronico",
            #         #         #     "coreo@gmail.com",
            #         #         #     "mail",
            #         #         #     "correo",
            #         #         #     "user",
            #         #         #     curso_publicado_.correo
            #         #         # ),
            #         #         # Location
            #         #         form_field(
            #         #             "Descripcion",
            #         #             "Describir el paquete",
            #         #             "text",
            #         #             "descripcion",
            #         #             "brush",
            #         #             curso_publicado_.descripcion
            #         #         ),
            #         #         flex_direction=[
            #         #             "column",
            #         #             "row",
            #         #             "row",
            #         #         ],
            #         #         spacing="3",
            #         #         width="100%",
            #         #     ),
            #         #     # rx.hstack(
                            
            #         #     #     form_field(
            #         #     #         "Detalle", "detalle", "text", "detalle", "briefcase",
            #         #     #         curso_publicado_.detalle
            #         #     #     ),
            #         #     #     spacing="3",
            #         #     #     width="100%",
            #         #     # ),
                       
            #         #     direction="column",
            #         #     spacing="3",
            #         # ),
            #         rx.flex(
            #             rx.dialog.close(
            #                 rx.button(
            #                     "Cancel",
            #                     variant="soft",
            #                     color_scheme="gray",
            #                 ),
            #             ),
            #             rx.form.submit(
            #                 rx.dialog.close(
            #                     rx.button("Actualizar paquete"),
            #                 ),
            #                 as_child=True,
            #             ),
            #             padding_top="2em",
            #             spacing="3",
            #             mt="4",
            #             justify="end",
            #         ),
            #         on_submit=CursoPublicadoState.update_curso_publicado_to_db,
            #         reset_on_submit=False,
            #     ),
            #     width="100%",
            #     direction="column",
            #     spacing="4",
            # ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

######################################

def _delete_curso_publicado__dialog(curso_publicado_):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("trash-2", size=22),
                color_scheme="red",
                size="2",
                variant="outline",
                #on_click=lambda: LaboratorioState.get_laboratorio(laboratorio),
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="trash", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Eliminar Paquete",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Eliminar Paquete info",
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
            rx.vstack(
                #card_ver_Paquete(curso_publicado_),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            # rx.flex(
            #             rx.dialog.close(
            #                 rx.button(
            #                     "Cancel",
            #                     variant="soft",
            #                     color_scheme="gray",
            #                 ),
            #             ),
            #             rx.form.submit(
            #                 rx.dialog.close(
            #                     rx.button("Eliminar Paquete",on_click=CursoPublicadoState.delete_paquete(curso_publicado_)),
            #                 ),
            #                 as_child=True,
            #             ),
            #             padding_top="2em",
            #             spacing="3",
            #             mt="4",
            #             justify="end",
            #         ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

#######################                  cargar archivos

###########################################################

def _pagination_view() -> rx.Component:
    return (
        rx.hstack(
            rx.text(
                "Page ",
                rx.code(CursoPublicadoState.page_number),
                f" of {CursoPublicadoState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=CursoPublicadoState.first_page,
                    opacity=rx.cond(CursoPublicadoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(CursoPublicadoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=CursoPublicadoState.prev_page,
                    opacity=rx.cond(CursoPublicadoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(CursoPublicadoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=CursoPublicadoState.next_page,
                    opacity=rx.cond(CursoPublicadoState.page_number == CursoPublicadoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        CursoPublicadoState.page_number == CursoPublicadoState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=CursoPublicadoState.last_page,
                    opacity=rx.cond(CursoPublicadoState.page_number == CursoPublicadoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        CursoPublicadoState.page_number == CursoPublicadoState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                align="center",
                spacing="2",
                justify="end",
            ),
            spacing="5",
            margin_top="1em",
            align="center",
            width="100%",
            justify="end",
        ),
    )


def main_table_curso_publicado() -> rx.Component:
    return rx.fragment(
        rx.flex(
            _add_curso_publicado_button(),
            rx.spacer(),
            rx.cond(
                CursoPublicadoState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=CursoPublicadoState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=CursoPublicadoState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "modalidad",
                    #"fecha_hora_registro"
                ],
                placeholder="Ordenar por: Fecha de registro",
                size="3",
                #on_change=State.set_sort_value,
                on_change=lambda sort_value: CursoPublicadoState.sort_values(sort_value),
            
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=CursoPublicadoState.filter_borrar_busqueda(),
                    display=rx.cond(CursoPublicadoState.search_value, "flex", "none"),
                ),
                value=CursoPublicadoState.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                #on_change=State.set_search_value,
                on_change=lambda value: CursoPublicadoState.filter_values(value),
            ),
            align="center",
            justify="end",
            spacing="3",
            wrap="wrap",
            width="100%",
            padding_bottom="1em",
        ),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    _header_cell("Modalidad", "square-user-round"),
                    _header_cell("Fecha de inicio", "mail"),
                    _header_cell("Fecha de conclucion", "person-standing"),
                    
                    # _header_cell("Logo", "user-round"),
                    # _header_cell("Portada", "map-pinned"),
                    # _header_cell("Contenido", "briefcase"),
                    # _header_cell("Video corto", "dollar-sign"),

                    _header_cell("Acciones", "cog"),

                    # _header_cell("Name", "square-user-round"),
                    # _header_cell("Team", "shield-half"),
                    # _header_cell("Number", "hash"),
                    # _header_cell("Position", "person-standing"),
                    # _header_cell("Age", "user"),
                    # _header_cell("Height", "ruler"),
                    # _header_cell("Weight", "weight"),
                    # _header_cell("College", "graduation-cap"),
                    # _header_cell("Salary", "dollar-sign"),
                ),
            ),
            rx.table.body(
                rx.foreach(
                    CursoPublicadoState.get_current_page,
                    lambda curso_publicado_, index: _show_cursos_publicados(curso_publicado_, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        _pagination_view(),
    )

##################################################
# def card_eliminar_Archivo(curso_publicado_):
#     return rx.card(
#         rx.data_list.root(
#             rx.data_list.item(
#                 rx.data_list.label("Tipo de archivo"),
#                 rx.data_list.value(
#                     rx.badge(
#                         f"{curso_publicado_.extension}",
#                         variant="soft",
#                         radius="full",
#                     )
#                 ),
#                 align="center",
#             ),
#             rx.data_list.item(
#                 rx.data_list.label("Nombre"),
#                 rx.data_list.value(f"{curso_publicado_.nombre}.{curso_publicado_.extension}"),
#             ),
#             # rx.data_list.item(
#             #     rx.data_list.label("Ruta"),
#             #     rx.data_list.value(f"{curso_publicado_.ruta}"),
#             #     align="center",
#             # ),
#             rx.data_list.item(
#                 rx.data_list.label("Tamano bytes"),
#                 rx.data_list.value(f"{curso_publicado_.tamano_bytes}  bytes"),
#                 align="center",
#             ),
#             # rx.data_list.item(
#             #     rx.data_list.label("Grupo Paquete"),
#             #     rx.data_list.value(f"{curso_publicado_.grupo_paquete}"),
#             #     align="center",
#             # ),
            
#         ),
#     ),
#################################################
# def card_ver_Paquete(curso_publicado_):
#     return rx.card(
#         rx.data_list.root(
#             rx.data_list.item(
#                 rx.data_list.label("Nivel del Paquete"),
#                 rx.data_list.value(
#                     rx.badge(
#                         f"{curso_publicado_.nivel}",
#                         variant="soft",
#                         radius="full",
#                     )
#                 ),
#                 align="center",
#             ),
#             rx.data_list.item(
#                 rx.data_list.label("Título del Paquete"),
#                 rx.data_list.value(f"{curso_publicado_.titulo}"),
#             ),

#             rx.data_list.item(
#                 rx.data_list.label("Descripción"),
#                 rx.data_list.value(f"{curso_publicado_.descripcion}"),
#                 align="center",
#             ),
            
            
#         ),
#     ),

def detalle_de_Instintucion_seleccionado(titulo:str,sub_titulo:str):
    return rx.card(
        rx.flex(
            rx.flex(
                #rx.avatar(fallback="Lasin I"),
                rx.flex(
                    rx.text(f"{titulo}", size="2", weight="bold"),
                    rx.text(
                        f"{sub_titulo}", size="1", color_scheme="gray"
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
            # ),
            # justify="between",
        ),
        width="100%",
    )

def detalle_de_costo_seleccionado(tipo_moneda:str,monto:str,descripcion:str):
    return rx.card(
        rx.flex(
            rx.flex(
                rx.avatar(fallback=f"{tipo_moneda}"),
                rx.flex(
                    rx.text(f"{monto}", size="2", weight="bold"),
                    rx.text(
                        f"{descripcion}", size="1", color_scheme="gray"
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
            # ),
            # justify="between",
        ),
        width="100%",
    )

def detalle_de_horario_y_laboratorio(laboratorio:str,hora:str,dias:str,latitud:str,longitud:str,descripcion_ubicacion:str):
    return rx.card(
        rx.flex(
            rx.flex(
                #rx.avatar(fallback="Lasin I"),
                rx.flex(
                    #rx.text(f"Laboratorio: {laboratorio}", size="2", weight="bold"),
                    rx.flex(
                        rx.hstack(
                            rx.text(
                                f"Hora:", size="1", color_scheme="gray"
                            ),
                            rx.badge(f"{hora}", variant="outline",size="1"),
                        ),
                        rx.hstack(
                            rx.text(
                                f"Dias:", size="1", color_scheme="gray"
                            ),
                            rx.badge(f"{dias}", variant="outline",size="1"),
                        ),
                        
                        flex_direction=[
                                "column",
                                "column",
                                "row",
                            ],
                            spacing="1",
                            width="100%",
                    ),
                    
                    direction="column",
                    spacing="1",
                ),
                # direction="row",
                # align_items="left",
                # spacing="2",
            ),
            #rx.flex(
                rx.hstack(
                    #rx.avatar(fallback="Lasin I"),
                    rx.icon(tag="map-pin",color="sky",size=30),
                    rx.flex(
                        rx.text(f"Laboratorio: {laboratorio}", size="2", weight="bold"),
                        rx.link(
                        f"{descripcion_ubicacion}",size="1", href=f"https://www.google.com/maps/search/?api=1&query={latitud}%2C{longitud}",is_external=True),
                        #f"{laboratorio.descripcion_ubicacion_gps}", href=f"https://www.google.com/maps/search/?api=1&query={laboratorio.latitud_ubicacion_gps}%2C{laboratorio.longitud_ubicacion_gps}",is_external=True),
                        direction="column",
                        spacing="1"
                    ),
                ),
                # align_items="center",
            #),
            # flex_direction=[
            #                     "column",
            #                     "column",
            #                     "row",
            # ],
            # justify="between",
            direction="column",
            spacing="3"
        ),
        
        
        width="100%",

    )

def detalle_de_fecha_de_inicio_y_finalizacion(duracion_numeros:str,duracion_unidades:str,fecha_inicio:str,fecha_conclucion:str,horas_por_dia:str):
    list_fecha=fecha_inicio.split("-")
    fecha_dia=list_fecha[2]
    fecha_mes=list_fecha[1]
    fecha_anio=list_fecha[0]
    return rx.card(
        rx.flex(
            rx.flex(
                            rx.flex(
                                rx.avatar(fallback=f"{fecha_dia}",size="4"),
                                rx.text(
                                    "Día", size="1", color_scheme="gray"
                                ),
                                spacing="0",
                                align="center",
                                direction="column",
                            ),
                            rx.flex(
                                rx.avatar(fallback=f"{fecha_mes}",size="4"),
                                rx.text(
                                    "Mes", size="1", color_scheme="gray"
                                ),
                                spacing="0",
                                align="center",
                                direction="column",
                            ),
                            rx.flex(
                                rx.avatar(fallback=f"{fecha_anio}",size="4"),
                                rx.text(
                                    "Año", size="1", color_scheme="gray"
                                ),
                                spacing="0",
                                align="center",
                                direction="column",
                            ),                            
                            direction="row",
                            spacing="1",
            ),
            rx.flex(
                rx.avatar(fallback=f"{duracion_numeros}",size="4"),
                rx.flex(
                    rx.text(f"{duracion_unidades}", size="2", weight="bold"),
                    rx.flex(
                        rx.text(
                            f"Conclusión: {fecha_conclucion}", size="1", color_scheme="gray"
                        ),
                        
                        # rx.text(
                        #     f"dia:{fecha_dia}  mes:{fecha_mes} anio:{fecha_anio}", size="1", color_scheme="gray"
                        # ),
                        # rx.text(
                        #     f"Inicio: {fecha_inicio}", size="1", color_scheme="gray"
                        # ),
                        
                            spacing="1",
                            width="100%",
                    ),
                    
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="2",
            ),
            rx.flex(
                rx.vstack(
                    rx.badge(f"{horas_por_dia} horas", size="1",variant="outline",color_scheme="gray"),
                    rx.text(
                            "por día", size="1", color_scheme="gray"
                    ),
                    spacing="1"
                ),

                #rx.icon(tag="chevron_right"),
                align_items="center",
                spacing="1"
            ),
            ##############
            flex_direction=[
                                "column",
                                "column",
                                "row",
                            ],
            ###############
            justify="between",
            spacing="3",
        ),
        width="100%",
    )
def detalle_de_instructor_seleccionado(foto_perfil:str,nombre_completo:str,especialidad:str):
    return rx.card(
        rx.flex(
            rx.flex(
                #rx.avatar(fallback="José Luis Ramos"),
                rx.image(
                        src=rx.get_upload_url(f"./{foto_perfil}"),
                        width="auto",height="50px",
                ),
                rx.flex(
                    rx.text(f"{nombre_completo}", size="2", weight="bold"),
                    rx.text(
                        f"Especialista en: {especialidad}", size="1", color_scheme="gray"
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
            # ),
            # justify="between",
        ),
        width="100%",
    )

def detalle_de_paquete_seleccionado(logo:str,titulo:str,nivel:str):
    return rx.card(
        rx.flex(
            rx.flex(
                rx.flex(
                            rx.image(
                                src=rx.get_upload_url(f"/{logo}"),   
                                #width="100%",
                                width="auto",
                                height="50px",
                            ),
                            align_items="center",
                        ),
                rx.flex(
                    rx.text(f"{titulo}", size="2", weight="bold"),
                    rx.hstack(
                        rx.text(
                            "Nivel", size="1", color_scheme="gray"
                        ),
                        rx.badge(f"{nivel}", variant="outline"),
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
            # justify="between",
        ),
        width="100%",
    )


# def mas_detalle_del_paquete_elegido():
#     return rx.card(
#             rx.card(
#                 rx.flex(
#                     rx.flex(
#                         rx.flex(
#                             #rx.avatar(fallback="JLR"),
#                             rx.flex(
#                                 rx.text("Machine Learning - Python", size="2", weight="bold"),
#                                 rx.text(
#                                     "requisitos: dominio del lenguaje Python básico", size="1", color_scheme="gray"
#                                 ),
#                                 direction="column",
#                                 spacing="1",
#                             ),
#                             direction="row",
#                             align_items="left",
#                             spacing="1",
#                         ),
#                         rx.flex(
#                             rx.image(
#                                 src="/python-svgrepo-com.svg",
#                                 #width="100%",
#                                 width="auto",
#                                 height="50px",
#                             ),
#                             align_items="center",
#                         ),
#                         spacing="2",
#                         justify="between",
#                     ),
#                     # rx.inset(
#                     #     rx.box(
#                     #         rx.image(
#                     #             src="/python_logo.png",
#                     #             #width="100%",
#                     #             width="auto",
#                     #             height="50px",
#                     #         ),
#                     #     ),
#                     #     width="100%",
#                     #     side="right",
#                     #     pl="current",
#                     # ),

#                     #direction="row",
#                     width="100%",
#                 ),
#                 #width="25vw",
#             ),
#             rx.inset(
#                 rx.image(
#                     src="/fondo_2.jpg",
#                     width="auto",
#                     height="100px",
#                 ),
#                 side="bottom",
#                 pt="current",
#             ),
#             width="25vw",

#     )

######################################

def mostrar_y_elegir_instructor():
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("scan-search", size=50),
                color_scheme="lime",
                size="2",
                variant="outline",
                #on_click=lambda: MultimediaArchivoState.load_entries(),
            ),
            
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="scan-search", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Seleccionar un Instructor",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Seleccionar instructor info",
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
            rx.vstack(
                rx.text("incorporar la lista de docentes"),
                #seleccionar_archivo_multimedia(tipo_archivo),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        # rx.form.submit(
                        #     rx.dialog.close(
                        #         rx.button("Eliminar Paquete")),
                        #     ),
                        #     as_child=True,
                        # ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

######################################

def mostrar_y_elegir_horario_y_laboratorio():
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("calendar-search", size=50),
                color_scheme="lime",
                size="2",
                variant="outline",
                #on_click=lambda: MultimediaArchivoState.load_entries(),
            ),
            
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="calendar-search", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Seleccionar horario_y_laboratorio",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Seleccionar horario_y_laboratorio info",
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
            rx.vstack(
                rx.text("incorporar la lista de horario_y_laboratorio"),
                #seleccionar_archivo_multimedia(tipo_archivo),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        # rx.form.submit(
                        #     rx.dialog.close(
                        #         rx.button("Eliminar Paquete")),
                        #     ),
                        #     as_child=True,
                        # ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )


######################################

def mostrar_y_elegir_paquete():
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("package-search", size=50),
                color_scheme="grass",
                size="2",
                variant="outline",
                #on_click=lambda: MultimediaArchivoState.load_entries(),
            ),
            
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="package-search", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Seleccionar un Paquete",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Seleccionar paquete info",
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
            rx.vstack(
                rx.text("incorporar la lista de paquetes"),
                #seleccionar_archivo_multimedia(tipo_archivo),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        # rx.form.submit(
                        #     rx.dialog.close(
                        #         rx.button("Eliminar Paquete")),
                        #     ),
                        #     as_child=True,
                        # ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

######################################

def mostrar_y_elegir_costo_del_curso():
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("arrow-right-left", size=50),
                color_scheme="grass",
                size="2",
                variant="outline",
                #on_click=lambda: MultimediaArchivoState.load_entries(),
            ),
            
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="arrow-right-left", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Seleccionar un costo_del_curso",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Seleccionar costo_del_curso info",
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
            rx.vstack(
                rx.text("incorporar la lista de costo_del_curso"),
                #seleccionar_archivo_multimedia(tipo_archivo),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        # rx.form.submit(
                        #     rx.dialog.close(
                        #         rx.button("Eliminar Paquete")),
                        #     ),
                        #     as_child=True,
                        # ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

######################################

def mostrar_y_elegir_institucion():
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("arrow-right-left", size=50),
                color_scheme="grass",
                size="2",
                variant="outline",
                #on_click=lambda: MultimediaArchivoState.load_entries(),
            ),
            
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="arrow-right-left", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Seleccionar una institucion",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Seleccionar una institucion info",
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
            rx.vstack(
                rx.text("incorporar la lista de instituciones"),
                #seleccionar_archivo_multimedia(tipo_archivo),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        # rx.form.submit(
                        #     rx.dialog.close(
                        #         rx.button("Eliminar Paquete")),
                        #     ),
                        #     as_child=True,
                        # ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

# def buscar_y_ordenar_archivo():
#     return rx.flex(
#             _add_archivos_button(),
#             rx.spacer(),
#             rx.cond(
#                 MultimediaArchivoState.sort_reverse,
#                 rx.icon(
#                     "arrow-down-z-a",
#                     size=28,
#                     stroke_width=1.5,
#                     cursor="pointer",
#                     on_click=MultimediaArchivoState.toggle_sort,
#                 ),
#                 rx.icon(
#                     "arrow-down-a-z",
#                     size=28,
#                     stroke_width=1.5,
#                     cursor="pointer",
#                     on_click=MultimediaArchivoState.toggle_sort,
#                 ),
#             ),
#             rx.select(
#                 [
#                     "nombre",
#                     "extension",
#                     "fecha_hora_registro"
#                 ],
#                 placeholder="Ordenar por: Nombre",
#                 size="3",
#                 #on_change=MultimediaArchivoState.set_sort_value,
#                 on_change=lambda sort_value: MultimediaArchivoState.sort_values(sort_value),
            
#             ),
#             rx.input(
#                 rx.input.slot(rx.icon("search")),
#                 rx.input.slot(
#                     rx.icon("x"),
#                     justify="end",
#                     cursor="pointer",
#                     on_click=MultimediaArchivoState.filter_borrar_busqueda(),
#                     display=rx.cond(MultimediaArchivoState.search_value, "flex", "none"),
#                 ),
#                 value=MultimediaArchivoState.search_value,
#                 placeholder="Search here...",
#                 size="3",
#                 max_width="250px",
#                 width="100%",
#                 variant="surface",
#                 color_scheme="gray",
#                 #on_change=MultimediaArchivoState.set_search_value,
#                 on_change=lambda value: MultimediaArchivoState.filter_values(value),
#             ),
#             align="center",
#             justify="end",
#             spacing="3",
#             wrap="wrap",
#             width="100%",
#             padding_bottom="1em",
#         ),


# def mostrar_imagen_seleccionado_video():
#     return rx.fragment(
#         rx.cond(
#                 CursoPublicadoState.archivo_video_corto_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
#                 rx.fragment(
#                     rx.video(
#                         url=rx.get_upload_url(f"./{CursoPublicadoState.archivo_video_corto_actual.nombre}.{CursoPublicadoState.archivo_video_corto_actual.extension}"),
#                         width="auto",height="200px",
#                                                 #on_click=lambda: CursoPublicadoState.set_archivo_video_actual(archivo_),
#                     ),
#                 ),
#                 rx.fragment(
#                     rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
#                 ),
#                             #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
#         ),
#     )
# def mostrar_imagen_seleccionado_contenido():
#     return rx.fragment(
#         rx.cond(
#                 CursoPublicadoState.archivo_contenido_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
#                 rx.fragment(
#                     rx.vstack(
#                         rx.image(
#                             src="/pdf-svgrepo-com.svg", 
#                             width="auto",height="80px",
#                                                             #on_click=lambda: CursoPublicadoState.set_archivo_contenido_actual(archivo_),
#                         ),
#                         rx.text(f"./{CursoPublicadoState.archivo_contenido_actual.nombre}.{CursoPublicadoState.archivo_contenido_actual.extension}"),
#                     ),
#                 ),
#                 rx.fragment(
#                     rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
#                 ),
#                             #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
#         ),
#     )

# def mostrar_imagen_seleccionado_portada():
#     return rx.fragment(
#         rx.cond(
#                 CursoPublicadoState.archivo_img_portada_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
#                 rx.fragment(
#                                 #rx.image(src=rx.get_upload_url(f"./{CursoPublicadoState.archivo_logo_actual.nombre}.{CursoPublicadoState.archivo_logo_actual.extension}"), width="auto",height="100px" ),                                  
#                     rx.image(
#                         src=rx.get_upload_url(f"./{CursoPublicadoState.archivo_img_portada_actual.nombre}.{CursoPublicadoState.archivo_img_portada_actual.extension}"),
#                         width="auto",height="100px",
#                                             #on_click=lambda: CursoPublicadoState.set_archivo_logo_actual(archivo_),
#                     ),
#                 ),
#                 rx.fragment(
#                     rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
#                 ),
#                             #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
#         ),
#     )
# def mostrar_imagen_seleccionado_logo():
#     return rx.fragment(
#         rx.cond(
#                 CursoPublicadoState.archivo_logo_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
#                 rx.fragment(
#                                 #rx.image(src=rx.get_upload_url(f"./{CursoPublicadoState.archivo_logo_actual.nombre}.{CursoPublicadoState.archivo_logo_actual.extension}"), width="auto",height="100px" ),                                  
#                     rx.image(
#                         src=rx.get_upload_url(f"./{CursoPublicadoState.archivo_logo_actual.nombre}.{CursoPublicadoState.archivo_logo_actual.extension}"),
#                         width="auto",height="100px",
#                                             #on_click=lambda: CursoPublicadoState.set_archivo_logo_actual(archivo_),
#                     ),
#                 ),
#                 rx.fragment(
#                     rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
#                 ),
#                             #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
#         ),
#     )
