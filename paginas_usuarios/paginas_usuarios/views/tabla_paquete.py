import reflex as rx


from ..backend.backend_paquete import Paquete,PaqueteState
from ..components.form_field import form_field,form_field_variables_con_estados
from ..components.gender_badges import gender_badge
from uuid import UUID, uuid4
from ..backend.backend_multimedia_archivos import Archivo,MultimediaArchivoState
from ..views.tabla_multimedia_archivo import _add_archivos_button

from ..models.modelos_join import PaqueteArchivo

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
def _show_multimedia_archivos(paquete_: PaqueteArchivo, index: int) -> rx.Component:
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
    #id_str_paquete=obtener_id_str(paquete_.id)#.to(str),
    #nombre_archivo_logo="./unnamed.png"
    # for archivo_ in PaqueteState.paquetes_y_sus_archivos.get(id_str_paquete):
    #     if archivo_.tipo_uso_archivo=="logo":
    #         nombre_archivo_logo=f"./{archivo_.nombre}.{archivo_.extencion}" "" if default_value is None else default_value,
    nombre_archivo_logo= paquete_.nombre_archivo_logo
    nombre_archivo_portada=paquete_.nombre_archivo_img_portada
    nombre_archivo_contenido=paquete_.nombre_archivo_contenido
    nombre_archivo_video=paquete_.nombre_archivo_video

    return rx.table.row(
        rx.table.row_header_cell(f"{paquete_.titulo} "),
        rx.table.cell(paquete_.nivel),
        rx.table.cell(paquete_.descripcion),

        rx.cond(
            paquete_.nombre_archivo_logo =="",
            rx.table.cell(
                rx.hstack(rx.image(src=(f"/image-68.svg"), width="auto",height="60px" )), #pdf-43
                align="center",
                justify="center"
            ),
            rx.fragment(
                rx.table.cell(rx.image(src=rx.get_upload_url(f"./{nombre_archivo_logo}"), width="auto",height="100px" )),
            ),
        ),
        rx.cond(
            paquete_.nombre_archivo_img_portada =="",
            rx.table.cell(
                rx.hstack(rx.image(src=(f"/image-68.svg"), width="auto",height="60px" )), #pdf-43
                align="center",
                justify="center"
            ),
            rx.fragment(
                rx.table.cell(rx.image(src=rx.get_upload_url(f"./{nombre_archivo_portada}"), width="auto",height="100px" )),
            ),
        ),
        rx.cond(
            paquete_.nombre_archivo_contenido =="",
            rx.table.cell(
                rx.hstack(rx.image(src=(f"/pdf-43.svg"), width="auto",height="60px" )), #
                align="center",
                justify="center"
            ),
            rx.fragment(
                rx.table.cell(rx.vstack(
                    rx.image(src=(f"/pdf-svgrepo-com.svg"), width="auto",height="50px" ),
                    rx.text(f"{nombre_archivo_contenido}")
                ),),
            ),
        ),
        rx.cond(
            paquete_.nombre_archivo_video =="",
            rx.table.cell(
                rx.hstack(rx.image(src=(f"/video-132.svg"), width="auto",height="60px" )), #pdf-43
                align="center",
                justify="center"
            ),
            rx.fragment(
                rx.table.cell(rx.video(url=rx.get_upload_url(f"./{nombre_archivo_video}"), width="auto",height="100px" )),                
            ),
        ),
        
        
        # rx.table.cell(paquete_.height), rx.video(url=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),width="auto",height="200px"),
        # rx.table.cell(paquete_.weight), src="/pdf-svgrepo-com.svg",    width="auto",height="80px",
        # rx.table.cell(paquete_.college),
        # rx.table.cell(paquete_.salary),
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
                #_update_archivo__dialog(paquete_),


                _update_paquete__dialog(paquete_),
                rx.cond(
                    True,#paquete_.esta_usado==False,
                    rx.fragment(
                        _delete_paquete__dialog(paquete_),
                    ),
                    #rx.text("gato")
                    
                ),
                

                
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


def _add_paquete_button() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=26),
                rx.text("Agregar Paquete ", size="4", display=["none", "none", "block"]),
                size="3",
                on_click=PaqueteState.vaciar_listas_de_archivos_elegidos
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
                        "Paquetees Onboarding",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Fill the form with the Paquetees info",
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
                            # Name
                            form_field_variables_con_estados(
                                "Título",
                                "Python I",
                                "text",
                                "titulo",
                                "box",
                                PaqueteState.set_titulo
                            ),
                            # Location
                            rx.vstack(
                                rx.hstack(
                                    rx.icon("blocks", size=16, stroke_width=1.5),
                                    rx.text("Nivel de paquete"),
                                    align="center",
                                    spacing="2",
                                ),
                                rx.select(
                                    PaqueteState.LISTA_NIVELES,
                                    placeholder="Seleccione Nivel",
                                    width="100%",
                                    value=PaqueteState.nivel,
                                    on_change=PaqueteState.set_nivel
                                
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
                        rx.vstack(
                           
                            form_field_variables_con_estados(
                                "Descripcion del paquete",
                                "Opcional",
                                "text", 
                                "descripcion",
                                "book-type",
                                PaqueteState.set_descripcion
                            ),
                            #spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Logo"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    mostrar_y_elegir_archivo_paquete__dialog("logo"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_logo(),
                                width="100%",
                            ),
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Portada"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.divider(),
                                    mostrar_y_elegir_archivo_paquete__dialog("portada"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_portada(),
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
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Documento"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    mostrar_y_elegir_archivo_paquete__dialog("documento"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_contenido(),
                                width="100%",
                            ),
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Video"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    mostrar_y_elegir_archivo_paquete__dialog("video"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_video(),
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
                                    disabled=PaqueteState.validar_cambios_atributos,
                                    on_click=PaqueteState.add_paquete_to_db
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
            max_width="450px",
            justify=["end", "end", "start"],
            padding="1.5em",
            border=f"2.5px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )


def _update_paquete__dialog(paquete_):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("square-pen", size=22),
                color_scheme="green",
                size="2",
                variant="outline",
                on_click=lambda: PaqueteState.get_paquete(paquete_),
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
            rx.flex(
                    rx.flex(
                        rx.hstack(
                            # Name
                            form_field_variables_con_estados(
                                "Título",
                                "Python I",
                                "text",
                                "titulo",
                                "box",
                                PaqueteState.set_titulo,
                                default_value=paquete_.titulo
                            ),
                            # Location
                            rx.vstack(
                                rx.hstack(
                                    rx.icon("blocks", size=16, stroke_width=1.5),
                                    rx.text("Nivel de paquete"),
                                    align="center",
                                    spacing="2",
                                ),
                                rx.select(
                                    PaqueteState.LISTA_NIVELES,
                                    placeholder="Seleccione Nivel",
                                    width="100%",
                                    value=PaqueteState.nivel,
                                    on_change=PaqueteState.set_nivel,
                                    default_value=paquete_.nivel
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
                        rx.vstack(
                           
                            form_field_variables_con_estados(
                                "Descripcion del paquete",
                                "Opcional",
                                "text", 
                                "descripcion",
                                "book-type",
                                PaqueteState.set_descripcion,
                                default_value=paquete_.descripcion
                            ),
                            #spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Logo"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    mostrar_y_elegir_archivo_paquete__dialog("logo"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_logo(),
                                width="100%",
                            ),
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Portada"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.divider(),
                                    mostrar_y_elegir_archivo_paquete__dialog("portada"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_portada(),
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
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Documento"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    mostrar_y_elegir_archivo_paquete__dialog("documento"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_contenido(),
                                width="100%",
                            ),
                            rx.vstack(
                                rx.flex(
                                    rx.hstack(
                                        rx.icon("book-type", size=16, stroke_width=1.5),
                                        rx.text("Video"),
                                        align="center",
                                        spacing="2",
                                    ),
                                    mostrar_y_elegir_archivo_paquete__dialog("video"),
                                                    
                                    direction="row",
                                    spacing="1",
                                    width="100%",
                                ),
                                mostrar_imagen_seleccionado_video(),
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
                                    "Actualizar Paquete ",
                                    disabled=PaqueteState.validar_cambios_atributos,
                                    on_click=PaqueteState.update_paquete_to_db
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
            #         #             paquete_.titulo
            #         #         ),
            #         #         # Location
            #         #         form_field(
            #         #             "Nivel",
            #         #             "Nivel de Paquete",
            #         #             "text",
            #         #             "nivel",
            #         #             "blocks",
            #         #             paquete_.nivel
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
            #         #         #     paquete_.correo
            #         #         # ),
            #         #         # Location
            #         #         form_field(
            #         #             "Descripcion",
            #         #             "Describir el paquete",
            #         #             "text",
            #         #             "descripcion",
            #         #             "brush",
            #         #             paquete_.descripcion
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
            #         #     #         paquete_.detalle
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
            #         on_submit=PaqueteState.update_paquete_to_db,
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

def _delete_paquete__dialog(paquete_):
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
                card_ver_Paquete(paquete_),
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
                        rx.form.submit(
                            rx.dialog.close(
                                rx.button("Eliminar Paquete",on_click=PaqueteState.delete_paquete(paquete_)),
                            ),
                            as_child=True,
                        ),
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

#######################                  cargar archivos

color = "rgb(107,99,246)"


def subir_archivos_varios():
    """The main view."""
    return rx.vstack(
        rx.upload(
            rx.vstack(
                rx.button(
                    "Select File",
                    color=color,
                    bg="white",
                    #border=f"1px solid {color}",
                ),
                rx.text(
                    "Arrastre y suelte archivos aquí o haga clic para seleccionar archivos"
                ),
            ),
            id="upload2",
            multiple=True,
            accept={
                "application/pdf": [".pdf"],
                "image/png": [".png"],
                "image/jpeg": [".jpg", ".jpeg"],
                "image/gif": [".gif"],
                "image/webp": [".webp"],
                "text/html": [".html", ".htm"],
                "video/mp4":[".mp4"]
            },
            max_files=15,
            disabled=False,
            no_keyboard=True,
            on_drop=PaqueteState.handle_upload(
                rx.upload_files(upload_id="upload2")
            ),
            border=f"1px dotted {color}",
            padding="1em",
        ),
        rx.hstack(
            rx.divider(margin="0"),
            rx.heading("Imágenes",size="1"),
            align="center",
            width="100%",
        ),
        rx.grid(
            rx.foreach(
                PaqueteState.img,
                lambda img: rx.vstack(
                    rx.image(src=rx.get_upload_url(img),width="100px",height="100px"),
                    rx.text(img),
                ),
            ),
            columns="2",
            spacing="1",
        ),
        rx.hstack(
            rx.divider(margin="0"),
            rx.heading("Videos",size="1"),
            align="center",
            width="100%",
        ),
        
        rx.grid(
            rx.foreach(
                PaqueteState.videos,
                lambda video: rx.vstack(
                    rx.video(url=rx.get_upload_url(video),width="100px",height="200px"),
                    rx.text(video),
                ),
            ),
            columns="2",
            spacing="1",
        ),
        rx.hstack(
            rx.divider(margin="0"),
            rx.heading("PDF's",size="1"),
            align="center",
            width="100%",
        ),
        rx.grid(
            rx.foreach(
                PaqueteState.pdf_s,
                lambda pdf: rx.vstack(
                    rx.image(src=rx.get_upload_url(pdf),width="100px",height="100px"),
                    rx.text(pdf),
                ),
            ),
            columns="2",
            spacing="1",
        ),
        rx.hstack(
            rx.divider(margin="0"),
            rx.heading("Otros archivos",size="1"),
            align="center",
            width="100%",
        ),
        rx.grid(
            rx.foreach(
                PaqueteState.otros_archivos,
                lambda otros_: rx.vstack(
                    rx.image(src=rx.get_upload_url(otros_),width="100px",height="100px"),
                    rx.text(otros_),
                ),
            ),
            columns="2",
            spacing="1",
        ),
        padding="1em",
    )

###########################################################

def _pagination_view() -> rx.Component:
    return (
        rx.hstack(
            rx.text(
                "Page ",
                rx.code(PaqueteState.page_number),
                f" of {PaqueteState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=PaqueteState.first_page,
                    opacity=rx.cond(PaqueteState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(PaqueteState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=PaqueteState.prev_page,
                    opacity=rx.cond(PaqueteState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(PaqueteState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=PaqueteState.next_page,
                    opacity=rx.cond(PaqueteState.page_number == PaqueteState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        PaqueteState.page_number == PaqueteState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=PaqueteState.last_page,
                    opacity=rx.cond(PaqueteState.page_number == PaqueteState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        PaqueteState.page_number == PaqueteState.total_pages, "gray", "accent"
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


def main_table_paquete_prurba() -> rx.Component:
    return rx.fragment(
        rx.flex(
            _add_paquete_button(),
            rx.spacer(),
            rx.cond(
                PaqueteState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=PaqueteState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=PaqueteState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "titulo",
                    "nivel",
                    "descripcion",
                    "fecha_hora_registro"
                ],
                placeholder="Ordenar por: Título",
                size="3",
                #on_change=State.set_sort_value,
                on_change=lambda sort_value: PaqueteState.sort_values(sort_value),
            
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=PaqueteState.filter_borrar_busqueda(),
                    display=rx.cond(PaqueteState.search_value, "flex", "none"),
                ),
                value=PaqueteState.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                #on_change=State.set_search_value,
                on_change=lambda value: PaqueteState.filter_values(value),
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
                    _header_cell("Nombre", "square-user-round"),
                    _header_cell("Nivel", "mail"),
                    _header_cell("Descripcion", "person-standing"),
                    
                    _header_cell("Logo", "user-round"),
                    _header_cell("Portada", "map-pinned"),
                    _header_cell("Contenido", "briefcase"),
                    _header_cell("Video corto", "dollar-sign"),

                    _header_cell("Actions", "cog"),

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
                    PaqueteState.get_current_page,
                    lambda paquete_, index: _show_multimedia_archivos(paquete_, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        _pagination_view(),
    )

##################################################
def card_eliminar_Archivo(paquete_):
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de archivo"),
                rx.data_list.value(
                    rx.badge(
                        f"{paquete_.extension}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre"),
                rx.data_list.value(f"{paquete_.nombre}.{paquete_.extension}"),
            ),
            # rx.data_list.item(
            #     rx.data_list.label("Ruta"),
            #     rx.data_list.value(f"{paquete_.ruta}"),
            #     align="center",
            # ),
            rx.data_list.item(
                rx.data_list.label("Tamano bytes"),
                rx.data_list.value(f"{paquete_.tamano_bytes}  bytes"),
                align="center",
            ),
            # rx.data_list.item(
            #     rx.data_list.label("Grupo Paquete"),
            #     rx.data_list.value(f"{paquete_.grupo_paquete}"),
            #     align="center",
            # ),
            
        ),
    ),
#################################################
def card_ver_Paquete(paquete_):
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Nivel del Paquete"),
                rx.data_list.value(
                    rx.badge(
                        f"{paquete_.nivel}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Título del Paquete"),
                rx.data_list.value(f"{paquete_.titulo}"),
            ),

            rx.data_list.item(
                rx.data_list.label("Descripción"),
                rx.data_list.value(f"{paquete_.descripcion}"),
                align="center",
            ),
            
            
        ),
    ),


def archivo_multimedia_logo(archivo_:Archivo, index:int):
    #es_imagen=MultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
    return rx.card(
        rx.dialog.close(
                                          
        rx.flex(
            rx.flex(
                rx.avatar(fallback=f"{index}"),
                
                        rx.image(
                            src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),
                            width="auto",height="100px",
                            #on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
                        ),
                
                rx.flex(
                    #rx.text(f"./{archivo_.nombre}.{archivo_.extension}", size="2", weight="bold"),
                    rx.text(
                        f"{archivo_.extension}", size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                rx.icon(tag="mouse-pointer-click"),
                align_items="center",
                #on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
            ),
            justify="between",
        ),
        on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
        ),
        
    )

def archivo_multimedia_video(archivo_:Archivo, index:int):
    #es_imagen=MultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
    return rx.card(
        rx.dialog.close(
                               
        rx.flex(
            rx.flex(
                rx.avatar(fallback=f"{index}"),
                
                        rx.video(
                                url=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),
                                width="auto",height="200px",
                                #on_click=lambda: PaqueteState.set_archivo_video_actual(archivo_),
                            ),
                
                rx.flex(
                    #rx.text(f"./{archivo_.nombre}.{archivo_.extension}", size="2", weight="bold"),
                    rx.text(
                        f"{archivo_.extension}", size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                rx.icon(tag="mouse-pointer-click"),
                align_items="center",
                #on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
            ),
            justify="between",
        ),
        on_click=lambda: PaqueteState.set_archivo_video_actual(archivo_),
    ),
    
    )


def archivo_multimedia_documento(archivo_:Archivo, index:int):
    #es_imagen=MultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
    return rx.card(
    rx.dialog.close(
                             
        rx.flex(
            rx.flex(
                rx.avatar(fallback=f"{index}"),
                        rx.hstack(
                            
                                    rx.image(
                                        src="/pdf-svgrepo-com.svg", 
                                        width="auto",height="40px",
                                        #on_click=lambda: PaqueteState.set_archivo_contenido_actual(archivo_),
                                    ),
                                    rx.text(f"./{archivo_.nombre}.{archivo_.extension}", size="2", weight="bold"),
                                ),
                        
                rx.flex(
                    #rx.text(f"./{archivo_.nombre}.{archivo_.extension}", size="2", weight="bold"),
                    rx.text(
                        f"{archivo_.extension}", size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                rx.icon(tag="mouse-pointer-click"),
                align_items="center",
                #on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
            ),
            justify="between",
        ),
        on_click=lambda: PaqueteState.set_archivo_contenido_actual(archivo_),
        ),
        
    )


def archivo_multimedia_portada(archivo_:Archivo, index:int):
    #es_imagen=MultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
    return rx.card(
        rx.dialog.close(
                                          
        rx.flex(
            rx.flex(
                rx.avatar(fallback=f"{index}"),
                
                        rx.image(
                            src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),
                            width="auto",height="100px",
                            #on_click=lambda: PaqueteState.set_archivo_imagen_portada_actual(archivo_),
                        ),
               
                rx.flex(
                    #rx.text(f"./{archivo_.nombre}.{archivo_.extension}", size="2", weight="bold"),
                    rx.text(
                        f"{archivo_.extension}", size="1", color_scheme="gray"
                    ),
                    direction="column",
                    spacing="1",
                ),
                direction="row",
                align_items="left",
                spacing="1",
            ),
            rx.flex(
                rx.icon(tag="mouse-pointer-click"),
                align_items="center",
                #on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
            ),
            justify="between",
        ),
        on_click=lambda: PaqueteState.set_archivo_imagen_portada_actual(archivo_),
        ),
        
    )
def seleccionar_archivo_multimedia(tipo_archivo:str):
    tipo_archivo_str=tipo_archivo.capitalize()
    return rx.card(
        rx.flex(
            # rx.input(
            #     rx.input.slot(
            #         rx.icon(tag="search"),
            #     ),
            #     placeholder="Search songs...",
            # ),
            buscar_y_ordenar_archivo(),

            rx.hstack(
                rx.divider(margin="0"),
                rx.heading(f"{tipo_archivo_str}(s)",size="1"),
                align="center",
                width="100%",
            ),
            rx.cond(
                tipo_archivo=="logo",
                rx.fragment(
                    rx.foreach(
                        MultimediaArchivoState.img,
                        lambda archivo_, index: archivo_multimedia_logo(archivo_, index),
                    ),
                ),
                rx.cond(
                    tipo_archivo=="video" ,
                    rx.fragment(
                        rx.foreach(
                            MultimediaArchivoState.videos,
                            lambda archivo_, index: archivo_multimedia_video(archivo_, index),
                        ),
                    ),
                    rx.cond(
                        tipo_archivo=="documento",
                        rx.fragment(
                            rx.foreach(
                                MultimediaArchivoState.pdf_s,
                                lambda archivo_, index: archivo_multimedia_documento(archivo_, index),
                            ),
                        ),
                        rx.cond(
                            tipo_archivo=="portada",
                            rx.fragment(
                                rx.foreach(
                                    MultimediaArchivoState.img,
                                    lambda archivo_, index: archivo_multimedia_portada(archivo_, index),
                                ),
                            ),
                            rx.fragment(
                                rx.text("no se ha encontrado archivos de multimedia..."),
                                # rx.foreach(
                                #     MultimediaArchivoState.otros_archivos,
                                #     lambda archivo_, index: archivo_multimedia_otros(archivo_, index,tipo_archivo),
                                # ),
                            ),
                        ),
                        
                    ),
                ),
            ),
            
            direction="column",
            #spacing="3",
        ),
        #style={"maxWidth": 500},
    )


######################################

def mostrar_y_elegir_archivo_paquete__dialog(tipo_archivo:str):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("image-plus", size=50),
                color_scheme="lime",
                size="2",
                variant="outline",
                #on_click=lambda: MultimediaArchivoState.load_entries(),
            ),
            
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="image-plus", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Seleccionar imagen",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Seleccionar imagen info",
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
                seleccionar_archivo_multimedia(tipo_archivo),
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
def buscar_y_ordenar_archivo():
    return rx.flex(
            _add_archivos_button(),
            rx.spacer(),
            rx.cond(
                MultimediaArchivoState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=MultimediaArchivoState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=MultimediaArchivoState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "nombre",
                    "extension",
                    "fecha_hora_registro"
                ],
                placeholder="Ordenar por: Nombre",
                size="3",
                #on_change=MultimediaArchivoState.set_sort_value,
                on_change=lambda sort_value: MultimediaArchivoState.sort_values(sort_value),
            
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=MultimediaArchivoState.filter_borrar_busqueda(),
                    display=rx.cond(MultimediaArchivoState.search_value, "flex", "none"),
                ),
                value=MultimediaArchivoState.search_value,
                placeholder="Search here...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                #on_change=MultimediaArchivoState.set_search_value,
                on_change=lambda value: MultimediaArchivoState.filter_values(value),
            ),
            align="center",
            justify="end",
            spacing="3",
            wrap="wrap",
            width="100%",
            padding_bottom="1em",
        ),


def mostrar_imagen_seleccionado_video():
    return rx.fragment(
        rx.cond(
                PaqueteState.archivo_video_corto_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
                rx.fragment(
                    rx.video(
                        url=rx.get_upload_url(f"./{PaqueteState.archivo_video_corto_actual.nombre}.{PaqueteState.archivo_video_corto_actual.extension}"),
                        width="auto",height="200px",
                                                #on_click=lambda: PaqueteState.set_archivo_video_actual(archivo_),
                    ),
                ),
                rx.fragment(
                    rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
                ),
                            #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
        ),
    )
def mostrar_imagen_seleccionado_contenido():
    return rx.fragment(
        rx.cond(
                PaqueteState.archivo_contenido_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
                rx.fragment(
                    rx.vstack(
                        rx.image(
                            src="/pdf-svgrepo-com.svg", 
                            width="auto",height="80px",
                                                            #on_click=lambda: PaqueteState.set_archivo_contenido_actual(archivo_),
                        ),
                        rx.text(f"./{PaqueteState.archivo_contenido_actual.nombre}.{PaqueteState.archivo_contenido_actual.extension}"),
                    ),
                ),
                rx.fragment(
                    rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
                ),
                            #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
        ),
    )

def mostrar_imagen_seleccionado_portada():
    return rx.fragment(
        rx.cond(
                PaqueteState.archivo_img_portada_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
                rx.fragment(
                                #rx.image(src=rx.get_upload_url(f"./{PaqueteState.archivo_logo_actual.nombre}.{PaqueteState.archivo_logo_actual.extension}"), width="auto",height="100px" ),                                  
                    rx.image(
                        src=rx.get_upload_url(f"./{PaqueteState.archivo_img_portada_actual.nombre}.{PaqueteState.archivo_img_portada_actual.extension}"),
                        width="auto",height="100px",
                                            #on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
                    ),
                ),
                rx.fragment(
                    rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
                ),
                            #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
        ),
    )
def mostrar_imagen_seleccionado_logo():
    return rx.fragment(
        rx.cond(
                PaqueteState.archivo_logo_actual.es_elegido,##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
                rx.fragment(
                                #rx.image(src=rx.get_upload_url(f"./{PaqueteState.archivo_logo_actual.nombre}.{PaqueteState.archivo_logo_actual.extension}"), width="auto",height="100px" ),                                  
                    rx.image(
                        src=rx.get_upload_url(f"./{PaqueteState.archivo_logo_actual.nombre}.{PaqueteState.archivo_logo_actual.extension}"),
                        width="auto",height="100px",
                                            #on_click=lambda: PaqueteState.set_archivo_logo_actual(archivo_),
                    ),
                ),
                rx.fragment(
                    rx.image(src="/area_buscar_imagen.svg", width="auto",height="80px" ),
                ),
                            #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
        ),
    )
