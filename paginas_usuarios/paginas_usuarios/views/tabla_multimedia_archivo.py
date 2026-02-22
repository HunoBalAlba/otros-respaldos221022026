import reflex as rx

from ..backend.backend_multimedia_archivos import Archivo, MultimediaArchivoState
#from ..backend.data_items import position_dict, teams_dict
#from ..components.item_badges import item_badge


def _header_cell(text: str, icon: str) -> rx.Component:
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            spacing="2",
        ),
    )


def _show_multimedia_archivos(archivo_: Archivo, index: int) -> rx.Component:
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
    es_imagen=MultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
    es_video=MultimediaArchivoState.EXTENSIONES_VIDEO.contains(archivo_.extension.lower())
    es_documento=MultimediaArchivoState.EXTENSIONES_DOCUMENTO.contains(archivo_.extension.lower())

    return rx.table.row(
        rx.table.row_header_cell(f"{archivo_.nombre}.{archivo_.extension} "),
        rx.cond(
            es_imagen,
            rx.fragment(
                rx.table.cell(rx.image(src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), width="auto",height="100px" )),
            ),
            rx.cond(
                es_video,
                rx.fragment(
                    rx.video(url=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),width="auto",height="200px"),
                ),
                rx.cond(
                    es_documento,
                    rx.fragment(
                        rx.cond(
                            archivo_.extension=="pdf",##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
                            rx.fragment(
                                rx.table.cell(rx.image(src="/pdf-svgrepo-com.svg", width="auto",height="80px" )),
                            ),
                            rx.fragment(
                                rx.table.cell(rx.image(src="/attach-svgrepo-com.svg", width="auto",height="80px" )),
                            ),
                            #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
                        ),
                        
                    ),
                    rx.fragment(
                        rx.table.cell(rx.image(src='/document-lock.svg', width="auto",height="80px" )),
                    ),
                ),
            ),
        ),
        # rx.table.cell(item_badge(archivo_.team, teams_dict)),
        # rx.table.cell(archivo_.number),
        # rx.table.cell(item_badge(archivo_.position, position_dict)),
        # rx.table.cell(archivo_.age),
        # rx.table.cell(archivo_.height),
        # rx.table.cell(archivo_.weight),
        # rx.table.cell(archivo_.college),
        # rx.table.cell(archivo_.salary),
        rx.table.cell(
            rx.hstack(
                # rx.cond(
                #     (LaboratorioMultimediaArchivoState.current_user.id == user.id),
                #     rx.button(
                #         rx.icon("mail-plus", size=22),
                #         rx.text("Generate Email", size="3"),
                #         color_scheme="blue",
                #         on_click=LaboratorioMultimediaArchivoState.generate_email(user),
                #         loading=LaboratorioMultimediaArchivoState.gen_response,
                #     ),
                #     rx.button(
                #         rx.icon("mail-plus", size=22),
                #         rx.text("Generate Email", size="3"),
                #         color_scheme="blue",
                #         on_click=LaboratorioMultimediaArchivoState.generate_email(user),
                #         disabled=LaboratorioMultimediaArchivoState.gen_response,
                #     ),
                # ),
                #_update_archivo__dialog(archivo_),
                vista_previa_de_imagen_dialog(archivo_),
                rx.cond(
                    True,#archivo_.esta_usado==False,
                    rx.fragment(
                        _delete_archivo__dialog(archivo_),
                    ),
                    #rx.text("gato")
                    
                ),
                
                # rx.icon_button(
                #     rx.icon("trash-2", size=22),
                #     on_click=lambda: LaboratorioMultimediaArchivoState.delete_customer(user.id),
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

def _add_archivos_button() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=26),
                rx.text("Agregar Archivo ", size="4", display=["none", "none", "block"]),
                size="3",
                #on_click=MultimediaArchivoState.
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="users", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Archivos Onboarding",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Fill the form with the Archivos info",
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
                #rx.form.root(
                    rx.flex(
                        rx.hstack(
                            # Name
                            #campo_grupo_paquete(),
                            # form_field(
                            #     "grupo_paquete",
                            #     "Python,Microsoft,Redes",
                            #     "text",
                            #     "grupo_paquete",
                            #     "user",
                            # ),
                            # # Location
                            # form_field(
                            #     "Moneda",
                            #     "Bs.",
                            #     "text",
                            #     "moneda",
                            #     "map-pinned",
                            # ),
                            # flex_direction=[
                            #     "column",
                            #     "row",
                            #     "row",
                            # ],
                            spacing="3",
                            width="100%",
                        ),
                        subir_archivos_varios(),
                       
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
                                rx.button("Agregar Archivo ",
                                          on_click=MultimediaArchivoState.add_archivo_to_db
                                          ),
                            ),
                            #as_child=True,
                        #),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    # on_submit=MultimediaArchivoState.add_archivo_to_db,
                    # reset_on_submit=False,
                #),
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


def _update_archivo__dialog(archivo_):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("crop", size=22),
                color_scheme="green",
                size="2",
                variant="outline",
                on_click=lambda: MultimediaArchivoState.get_archivo(archivo_),
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="crop", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Editar Archivo",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Editar Archivo info",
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
                            card_mostrar_imagen(archivo_),
                            # form_field(
                            #     "grupo_paquete",
                            #     "Python,Microsoft,Redes",
                            #     "text",
                            #     "grupo_paquete",
                            #     "user",
                            #     archivo_.grupo_paquete
                            # ),
                            # form_field(
                            #     "Moneda",
                            #     "Bs.",
                            #     "text",
                            #     "moneda",
                            #     "map-pinned",
                            #     archivo_.moneda,
                            # ),
                            # flex_direction=[
                            #     "column",
                            #     "row",
                            #     "row",
                            # ],
                            spacing="3",
                            width="100%",
                        ),
                        # rx.hstack(
                        #     form_field(
                        #         "Descripcion",
                        #         "describir Archivo",
                        #         "text",
                        #         "descripcion",
                        #         "briefcase",
                        #         archivo_.descripcion,
                        #     ),
                            
                        #     spacing="3",
                        #     width="100%",
                        # ),
                       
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
                        rx.form.submit(
                            rx.dialog.close(
                                rx.button("Actualizar Archivo"),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=MultimediaArchivoState.update_archivo_to_db,
                    reset_on_submit=False,
                ),
                width="100%",
                direction="column",
                spacing="4",
            ),
            max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

######################################

def _delete_archivo__dialog(archivo_):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("trash-2", size=22),
                color_scheme="red",
                size="2",
                variant="outline",
                #on_click=lambda: LaboratorioMultimediaArchivoState.get_laboratorio(laboratorio),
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
                        "Eliminar archivo",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Eliminar archivo info",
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
                card_eliminar_Archivo(archivo_),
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
                                rx.button("Eliminar Archivo",on_click=MultimediaArchivoState.delete_archivo(archivo_)),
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
                "image/svg": [".svg"],
                "image/webp": [".webp"],
                "text/html": [".html", ".htm"],
                "video/mp4":[".mp4"]
            },
            max_files=15,
            disabled=False,
            no_keyboard=True,
            on_drop=MultimediaArchivoState.handle_upload(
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
                MultimediaArchivoState.img_nuevas,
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
                MultimediaArchivoState.videos_nuevas,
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
                MultimediaArchivoState.pdf_s_nuevas,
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
                MultimediaArchivoState.otros_archivos_nuevas,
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
                rx.code(MultimediaArchivoState.page_number),
                f" of {MultimediaArchivoState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=MultimediaArchivoState.first_page,
                    opacity=rx.cond(MultimediaArchivoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(MultimediaArchivoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=MultimediaArchivoState.prev_page,
                    opacity=rx.cond(MultimediaArchivoState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(MultimediaArchivoState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=MultimediaArchivoState.next_page,
                    opacity=rx.cond(MultimediaArchivoState.page_number == MultimediaArchivoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        MultimediaArchivoState.page_number == MultimediaArchivoState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=MultimediaArchivoState.last_page,
                    opacity=rx.cond(MultimediaArchivoState.page_number == MultimediaArchivoState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        MultimediaArchivoState.page_number == MultimediaArchivoState.total_pages, "gray", "accent"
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


def main_table_Archivos() -> rx.Component:
    return rx.fragment(
        rx.flex(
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
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    _header_cell("Nombre", "square-user-round"),
                    _header_cell("Vista en miniatura", "mail"),
                    #_header_cell("fecha_hora_registro", "person-standing"),
                    #_header_cell("Ruta", "user-round"),
                    # _header_cell("Location", "map-pinned"),
                    # _header_cell("Job", "briefcase"),
                    # _header_cell("Salary", "dollar-sign"),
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
                    MultimediaArchivoState.get_current_page,
                    lambda archivo_, index: _show_multimedia_archivos(archivo_, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        _pagination_view(),
    )

##################################################
def card_eliminar_Archivo(archivo_):
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de archivo"),
                rx.data_list.value(
                    rx.badge(
                        f"{archivo_.extension}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre"),
                rx.data_list.value(f"{archivo_.nombre}.{archivo_.extension}"),
            ),
            # rx.data_list.item(
            #     rx.data_list.label("Ruta"),
            #     rx.data_list.value(f"{archivo_.ruta}"),
            #     align="center",
            # ),
            rx.data_list.item(
                rx.data_list.label("Tamano bytes"),
                rx.data_list.value(f"{archivo_.tamano_bytes}  bytes"),
                align="center",
            ),
            # rx.data_list.item(
            #     rx.data_list.label("Grupo Paquete"),
            #     rx.data_list.value(f"{archivo_.grupo_paquete}"),
            #     align="center",
            # ),
            
        ),
    ),

###################3
def vista_previa_de_imagen_dialog(archivo_):
    es_imagen=MultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
    es_video=MultimediaArchivoState.EXTENSIONES_VIDEO.contains(archivo_.extension.lower())
    es_documento=MultimediaArchivoState.EXTENSIONES_DOCUMENTO.contains(archivo_.extension.lower())

    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("image-play", size=22),
                color_scheme="purple",
                size="2",
                variant="outline",
                #on_click=lambda: LaboratorioMultimediaArchivoState.get_laboratorio(laboratorio),
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="image-play", size=34),
                    color_scheme="purple",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Vista previa de archivo",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "vista previa de archivo  info",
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
                rx.cond(
                    es_imagen,
                    rx.fragment(
                        rx.table.cell(rx.image(src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), width="100%",height="100%" )),
                    ),
                    rx.cond(
                        es_video,
                        rx.fragment(
                            rx.video(url=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),width="100%",height="100%"),
                        ),
                        rx.cond(
                            es_documento,
                            rx.fragment(
                                rx.table.cell(rx.image(src="/pdf-svgrepo-com.svg",  width="auto",height="auto" )),
                            ),
                            rx.fragment(
                                rx.table.cell(rx.image(src='/document-lock.svg',  width="auto",height="auto" )),
                            ),
                        ),
                    ),
                ),
                #card_mostrar_imagen(archivo_),
                height="100%",
                spacing="4",
                margin_bottom="1.5em",
                align_items="center",
                width="100%",
            ),
            rx.flex(
                        rx.dialog.close(
                            rx.button(
                                "cerrar",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        # rx.form.submit(
                        #     rx.dialog.close(
                        #         rx.button("Eliminar Archivo",on_click=MultimediaArchivoState.delete_archivo(archivo_)),
                        #     ),
                        #     as_child=True,
                        # ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
            #max_width="450px",
            padding="1.5em",
            border=f"2px solid {rx.color('accent', 7)}",
            border_radius="25px",
        ),
    )

def card_mostrar_imagen(archivo_):
    return rx.image(src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), width="auto",height="auto" )

# import reflex as rx

# from ..backend.backend_multimedia_archivos import Archivo,MultimediaArchivoState
# from ..components.form_field import form_field
# from ..components.gender_badges import gender_badge
# #from ..components.subir_archivos import subir_archivos_varios

# def _header_cell(text: str, icon: str):
#     return rx.table.column_header_cell(
#         rx.hstack(
#             rx.icon(icon, size=18),
#             rx.text(text),
#             align="center",
#             spacing="2",
#         ),
#     )


# def _show_multimedia_archivos(archivo_: Archivo):
#     """Show a Laboratorio in a table row."""
#     #fecha_hora=archivo_.fecha_hora_registro.strftime("%Y-%m-%d %H:%M:%S")
#     es_imagen=MultimediaArchivoMultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
#     es_video=MultimediaArchivoMultimediaArchivoState.EXTENSIONES_VIDEO.contains(archivo_.extension.lower())
#     es_documento=MultimediaArchivoMultimediaArchivoState.EXTENSIONES_DOCUMENTO.contains(archivo_.extension.lower())

#     return rx.table.row(
#         rx.table.row_header_cell(f"{archivo_.nombre}.{archivo_.extension} "),
#         #rx.image(src=rx.get_upload_url("./212.webp"),width="240px",height="426px"),
#         #rx.video(url=rx.get_upload_url(video),width="100px",height="200px"),
#         rx.cond(
#             es_imagen,
#             rx.fragment(
#                 rx.table.cell(rx.image(src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), width="auto",height="100px" )),
#             ),
#             rx.cond(
#                 es_video,
#                 rx.fragment(
#                     rx.video(url=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),width="auto",height="200px"),
#                 ),
#                 rx.cond(
#                     es_documento,
#                     rx.fragment(
#                         rx.cond(
#                             archivo_.extension=="pdf",##rx.image(src='/logo_i.png',width="130px",border_radius="15px,50px"),
#                             rx.fragment(
#                                 rx.table.cell(rx.image(src="/pdf-svgrepo-com.svg", width="auto",height="80px" )),
#                             ),
#                             rx.fragment(
#                                 rx.table.cell(rx.image(src="/attach-svgrepo-com.svg", width="auto",height="80px" )),
#                             ),
#                             #(src='/pinned-document-svgrepo-com.svg'  attach-svgrepo-com
#                         ),
                        
#                     ),
#                     rx.fragment(
#                         rx.table.cell(rx.image(src='/document-lock.svg', width="auto",height="80px" )),
#                     ),
#                 ),
#             ),
#         ),


#         #rx.table.cell(rx.image(src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), width="100px",height="100px" )),
#         #rx.table.cell(archivo_.ruta),
#         #rx.table.cell(archivo_.descripcion),
#         # rx.table.cell(
#         #     rx.match(
#         #         user.gender,
#         #         ("Male", gender_badge("Male")),
#         #         ("Female", gender_badge("Female")),
#         #         ("Other", gender_badge("Other")),
#         #         gender_badge("Other"),
#         #     )
#         # ),
#         # rx.table.cell(user.location),
#         # rx.table.cell(user.job),
#         # rx.table.cell(user.salary),
#         rx.table.cell(
#             rx.hstack(
#                 # rx.cond(
#                 #     (LaboratorioMultimediaArchivoState.current_user.id == user.id),
#                 #     rx.button(
#                 #         rx.icon("mail-plus", size=22),
#                 #         rx.text("Generate Email", size="3"),
#                 #         color_scheme="blue",
#                 #         on_click=LaboratorioMultimediaArchivoState.generate_email(user),
#                 #         loading=LaboratorioMultimediaArchivoState.gen_response,
#                 #     ),
#                 #     rx.button(
#                 #         rx.icon("mail-plus", size=22),
#                 #         rx.text("Generate Email", size="3"),
#                 #         color_scheme="blue",
#                 #         on_click=LaboratorioMultimediaArchivoState.generate_email(user),
#                 #         disabled=LaboratorioMultimediaArchivoState.gen_response,
#                 #     ),
#                 # ),
#                 #_update_archivo__dialog(archivo_),
#                 vista_previa_de_imagen_dialog(archivo_),
#                 rx.cond(
#                     True,#archivo_.esta_usado==False,
#                     rx.fragment(
#                         _delete_archivo__dialog(archivo_),
#                     ),
#                     #rx.text("gato")
                    
#                 ),
                
#                 # rx.icon_button(
#                 #     rx.icon("trash-2", size=22),
#                 #     on_click=lambda: LaboratorioMultimediaArchivoState.delete_customer(user.id),
#                 #     size="2",
#                 #     variant="solid",
#                 #     color_scheme="red",
#                 # ),
#                 min_width="max-content",
#             )
#         ),
#         style={"_hover": {"bg": rx.color("accent", 2)}},
#         align="center",
#     )

# def campo_grupo_paquete():
#     return rx.flex(
#             rx.hstack(
#                 rx.icon("plus", size=16, stroke_width=1.5),
#                 rx.text("Grupo de Paquetes"),
#                 align="center",
#                 spacing="2",
#             ),
#             rx.input(
#                     placeholder="Python,Microsoft,Redes",
#                     type="text", 
#                     on_change=MultimediaArchivoMultimediaArchivoState.set_grupo_paquete
#                 ),
            
            
#             direction="column",
#             spacing="1",
#         ),

# def _add_archivos_button() -> rx.Component:
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.button(
#                 rx.icon("plus", size=26),
#                 rx.text("Agregar Archivo ", size="4", display=["none", "none", "block"]),
#                 size="3",
#             ),
#         ),
#         rx.dialog.content(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="users", size=34),
#                     color_scheme="blue",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.dialog.title(
#                         "Archivos Onboarding",
#                         weight="bold",
#                         margin="0",
#                     ),
#                     rx.dialog.description(
#                         "Fill the form with the Archivos info",
#                     ),
#                     spacing="1",
#                     height="100%",
#                     align_items="start",
#                 ),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.flex(
#                 #rx.form.root(
#                     rx.flex(
#                         rx.hstack(
#                             # Name
#                             #campo_grupo_paquete(),
#                             # form_field(
#                             #     "grupo_paquete",
#                             #     "Python,Microsoft,Redes",
#                             #     "text",
#                             #     "grupo_paquete",
#                             #     "user",
#                             # ),
#                             # # Location
#                             # form_field(
#                             #     "Moneda",
#                             #     "Bs.",
#                             #     "text",
#                             #     "moneda",
#                             #     "map-pinned",
#                             # ),
#                             # flex_direction=[
#                             #     "column",
#                             #     "row",
#                             #     "row",
#                             # ],
#                             spacing="3",
#                             width="100%",
#                         ),
#                         subir_archivos_varios(),
                       
#                         width="100%",
#                         direction="column",
#                         spacing="3",
#                     ),
#                     rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "Cancel",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         #rx.form.submit(
#                             rx.dialog.close(
#                                 rx.button("Agregar Archivo ",
#                                           on_click=MultimediaArchivoMultimediaArchivoState.add_archivo_to_db
#                                           ),
#                             ),
#                             #as_child=True,
#                         #),
#                         padding_top="2em",
#                         spacing="3",
#                         mt="4",
#                         justify="end",
#                     ),
#                     # on_submit=MultimediaArchivoMultimediaArchivoState.add_archivo_to_db,
#                     # reset_on_submit=False,
#                 #),
#                 width="100%",
#                 direction="column",
#                 spacing="4",
#             ),
#             width="100%",
#             max_width="450px",
#             justify=["end", "end", "start"],
#             padding="1.5em",
#             border=f"2.5px solid {rx.color('accent', 7)}",
#             border_radius="25px",
#         ),
#     )


# def _update_archivo__dialog(archivo_):
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.icon_button(
#                 rx.icon("crop", size=22),
#                 color_scheme="green",
#                 size="2",
#                 variant="outline",
#                 on_click=lambda: MultimediaArchivoMultimediaArchivoState.get_archivo(archivo_),
#             ),
#         ),
#         rx.dialog.content(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="crop", size=34),
#                     color_scheme="blue",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.dialog.title(
#                         "Editar Archivo",
#                         weight="bold",
#                         margin="0",
#                     ),
#                     rx.dialog.description(
#                         "Editar Archivo info",
#                     ),
#                     spacing="1",
#                     height="100%",
#                     align_items="start",
#                 ),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.flex(
#                 rx.form.root(
#                     rx.flex(
#                         rx.hstack(
#                             card_mostrar_imagen(archivo_),
#                             # form_field(
#                             #     "grupo_paquete",
#                             #     "Python,Microsoft,Redes",
#                             #     "text",
#                             #     "grupo_paquete",
#                             #     "user",
#                             #     archivo_.grupo_paquete
#                             # ),
#                             # form_field(
#                             #     "Moneda",
#                             #     "Bs.",
#                             #     "text",
#                             #     "moneda",
#                             #     "map-pinned",
#                             #     archivo_.moneda,
#                             # ),
#                             # flex_direction=[
#                             #     "column",
#                             #     "row",
#                             #     "row",
#                             # ],
#                             spacing="3",
#                             width="100%",
#                         ),
#                         # rx.hstack(
#                         #     form_field(
#                         #         "Descripcion",
#                         #         "describir Archivo",
#                         #         "text",
#                         #         "descripcion",
#                         #         "briefcase",
#                         #         archivo_.descripcion,
#                         #     ),
                            
#                         #     spacing="3",
#                         #     width="100%",
#                         # ),
                       
#                         direction="column",
#                         spacing="3",
#                     ),
#                     rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "Cancel",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         rx.form.submit(
#                             rx.dialog.close(
#                                 rx.button("Actualizar Archivo"),
#                             ),
#                             as_child=True,
#                         ),
#                         padding_top="2em",
#                         spacing="3",
#                         mt="4",
#                         justify="end",
#                     ),
#                     on_submit=MultimediaArchivoMultimediaArchivoState.update_archivo_to_db,
#                     reset_on_submit=False,
#                 ),
#                 width="100%",
#                 direction="column",
#                 spacing="4",
#             ),
#             max_width="450px",
#             padding="1.5em",
#             border=f"2px solid {rx.color('accent', 7)}",
#             border_radius="25px",
#         ),
#     )

# ######################################

# def _delete_archivo__dialog(archivo_):
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.icon_button(
#                 rx.icon("trash-2", size=22),
#                 color_scheme="red",
#                 size="2",
#                 variant="outline",
#                 #on_click=lambda: LaboratorioMultimediaArchivoState.get_laboratorio(laboratorio),
#             ),
#         ),
#         rx.dialog.content(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="trash", size=34),
#                     color_scheme="blue",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.dialog.title(
#                         "Eliminar archivo",
#                         weight="bold",
#                         margin="0",
#                     ),
#                     rx.dialog.description(
#                         "Eliminar archivo info",
#                     ),
#                     spacing="1",
#                     height="100%",
#                     align_items="start",
                    
#                 ),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.vstack(
#                 card_eliminar_Archivo(archivo_),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "Cancel",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         rx.form.submit(
#                             rx.dialog.close(
#                                 rx.button("Eliminar Archivo",on_click=MultimediaArchivoMultimediaArchivoState.delete_archivo(archivo_)),
#                             ),
#                             as_child=True,
#                         ),
#                         padding_top="2em",
#                         spacing="3",
#                         mt="4",
#                         justify="end",
#                     ),
#             max_width="450px",
#             padding="1.5em",
#             border=f"2px solid {rx.color('accent', 7)}",
#             border_radius="25px",
#         ),
#     )
# #######################                  cargar archivos

# color = "rgb(107,99,246)"


# def subir_archivos_varios():
#     """The main view."""
#     return rx.vstack(
#         rx.upload(
#             rx.vstack(
#                 rx.button(
#                     "Select File",
#                     color=color,
#                     bg="white",
#                     #border=f"1px solid {color}",
#                 ),
#                 rx.text(
#                     "Arrastre y suelte archivos aquí o haga clic para seleccionar archivos"
#                 ),
#             ),
#             id="upload2",
#             multiple=True,
#             accept={
#                 "application/pdf": [".pdf"],
#                 "image/png": [".png"],
#                 "image/jpeg": [".jpg", ".jpeg"],
#                 "image/gif": [".gif"],
#                 "image/webp": [".webp"],
#                 "text/html": [".html", ".htm"],
#                 "video/mp4":[".mp4"]
#             },
#             max_files=15,
#             disabled=False,
#             no_keyboard=True,
#             on_drop=MultimediaArchivoMultimediaArchivoState.handle_upload(
#                 rx.upload_files(upload_id="upload2")
#             ),
#             border=f"1px dotted {color}",
#             padding="1em",
#         ),
#         rx.hstack(
#             rx.divider(margin="0"),
#             rx.heading("Imágenes",size="1"),
#             align="center",
#             width="100%",
#         ),
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoMultimediaArchivoState.img,
#                 lambda img: rx.vstack(
#                     rx.image(src=rx.get_upload_url(img),width="100px",height="100px"),
#                     rx.text(img),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         rx.hstack(
#             rx.divider(margin="0"),
#             rx.heading("Videos",size="1"),
#             align="center",
#             width="100%",
#         ),
        
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoMultimediaArchivoState.videos,
#                 lambda video: rx.vstack(
#                     rx.video(url=rx.get_upload_url(video),width="100px",height="200px"),
#                     rx.text(video),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         rx.hstack(
#             rx.divider(margin="0"),
#             rx.heading("PDF's",size="1"),
#             align="center",
#             width="100%",
#         ),
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoMultimediaArchivoState.pdf_s,
#                 lambda pdf: rx.vstack(
#                     rx.image(src=rx.get_upload_url(pdf),width="100px",height="100px"),
#                     rx.text(pdf),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         rx.hstack(
#             rx.divider(margin="0"),
#             rx.heading("Otros archivos",size="1"),
#             align="center",
#             width="100%",
#         ),
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoMultimediaArchivoState.otros_archivos,
#                 lambda otros_: rx.vstack(
#                     rx.image(src=rx.get_upload_url(otros_),width="100px",height="100px"),
#                     rx.text(otros_),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         padding="1em",
#     )

# #############################
# def main_table_Archivos():
#     return rx.fragment(
#         rx.flex(
#             _add_archivos_button(),
#             rx.spacer(),
#             rx.cond(
#                 MultimediaArchivoMultimediaArchivoState.sort_reverse,
#                 rx.icon(
#                     "arrow-down-z-a",
#                     size=28,
#                     stroke_width=1.5,
#                     cursor="pointer",
#                     on_click=MultimediaArchivoMultimediaArchivoState.toggle_sort,
#                 ),
#                 rx.icon(
#                     "arrow-down-a-z",
#                     size=28,
#                     stroke_width=1.5,
#                     cursor="pointer",
#                     on_click=MultimediaArchivoMultimediaArchivoState.toggle_sort,
#                 ),
#             ),
#             rx.select(
#                 [
#                     "nombre",
#                     "extension",
                    
#                 ],
#                 placeholder="Ordenar por: Nombre",
#                 size="3",
#                 on_change=lambda sort_value: MultimediaArchivoMultimediaArchivoState.sort_values(sort_value),
#             ),
#             rx.input(
#                 rx.input.slot(rx.icon("search")),
#                 placeholder="Buscar...",
#                 size="3",
#                 max_width="225px",
#                 width="100%",
#                 variant="surface",
#                 on_change=lambda value: MultimediaArchivoMultimediaArchivoState.filter_values(value),
#             ),
#             justify="end",
#             align="center",
#             spacing="3",
#             wrap="wrap",
#             width="100%",
#             padding_bottom="1em",
#         ),
#         rx.table.root(
#             rx.table.header(
#                 rx.table.row(
#                     _header_cell("Nombre", "square-user-round"),
#                     _header_cell("Vista en miniatura", "mail"),
#                     #_header_cell("fecha_hora_registro", "person-standing"),
#                     #_header_cell("Ruta", "user-round"),
#                     # _header_cell("Location", "map-pinned"),
#                     # _header_cell("Job", "briefcase"),
#                     # _header_cell("Salary", "dollar-sign"),
#                     _header_cell("Actions", "cog"),
#                 ),
#             ),
#             rx.table.body(rx.foreach(MultimediaArchivoMultimediaArchivoState.archivos, _show_multimedia_archivos)),
#             variant="surface",
#             size="3",
#             width="100%",
#         ),
#     )
# ##################################################
# def card_eliminar_Archivo(archivo_):
#     return rx.card(
#         rx.data_list.root(
#             rx.data_list.item(
#                 rx.data_list.label("Tipo de archivo"),
#                 rx.data_list.value(
#                     rx.badge(
#                         f"{archivo_.extension}",
#                         variant="soft",
#                         radius="full",
#                     )
#                 ),
#                 align="center",
#             ),
#             rx.data_list.item(
#                 rx.data_list.label("Nombre"),
#                 rx.data_list.value(f"{archivo_.nombre}.{archivo_.extension}"),
#             ),
#             # rx.data_list.item(
#             #     rx.data_list.label("Ruta"),
#             #     rx.data_list.value(f"{archivo_.ruta}"),
#             #     align="center",
#             # ),
#             rx.data_list.item(
#                 rx.data_list.label("Tamano bytes"),
#                 rx.data_list.value(f"{archivo_.tamano_bytes}  bytes"),
#                 align="center",
#             ),
#             # rx.data_list.item(
#             #     rx.data_list.label("Grupo Paquete"),
#             #     rx.data_list.value(f"{archivo_.grupo_paquete}"),
#             #     align="center",
#             # ),
            
#         ),
#     ),

# ###################3
# def vista_previa_de_imagen_dialog(archivo_):
#     es_imagen=MultimediaArchivoMultimediaArchivoState.EXTENSIONES_IMAGEN.contains(archivo_.extension.lower())
#     es_video=MultimediaArchivoMultimediaArchivoState.EXTENSIONES_VIDEO.contains(archivo_.extension.lower())
#     es_documento=MultimediaArchivoMultimediaArchivoState.EXTENSIONES_DOCUMENTO.contains(archivo_.extension.lower())

#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.icon_button(
#                 rx.icon("image-play", size=22),
#                 color_scheme="purple",
#                 size="2",
#                 variant="outline",
#                 #on_click=lambda: LaboratorioMultimediaArchivoState.get_laboratorio(laboratorio),
#             ),
#         ),
#         rx.dialog.content(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="image-play", size=34),
#                     color_scheme="purple",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.dialog.title(
#                         "Vista previa de archivo",
#                         weight="bold",
#                         margin="0",
#                     ),
#                     rx.dialog.description(
#                         "vista previa de archivo  info",
#                     ),
#                     spacing="1",
#                     height="100%",
#                     align_items="start",
                    
#                 ),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.vstack(
#                 rx.cond(
#                     es_imagen,
#                     rx.fragment(
#                         rx.table.cell(rx.image(src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), width="100%",height="100%" )),
#                     ),
#                     rx.cond(
#                         es_video,
#                         rx.fragment(
#                             rx.video(url=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"),width="100%",height="100%"),
#                         ),
#                         rx.cond(
#                             es_documento,
#                             rx.fragment(
#                                 rx.table.cell(rx.image(src="/pdf-svgrepo-com.svg",  width="auto",height="auto" )),
#                             ),
#                             rx.fragment(
#                                 rx.table.cell(rx.image(src='/document-lock.svg',  width="auto",height="auto" )),
#                             ),
#                         ),
#                     ),
#                 ),
#                 #card_mostrar_imagen(archivo_),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "cerrar",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         # rx.form.submit(
#                         #     rx.dialog.close(
#                         #         rx.button("Eliminar Archivo",on_click=MultimediaArchivoMultimediaArchivoState.delete_archivo(archivo_)),
#                         #     ),
#                         #     as_child=True,
#                         # ),
#                         padding_top="2em",
#                         spacing="3",
#                         mt="4",
#                         justify="end",
#                     ),
#             #max_width="450px",
#             padding="1.5em",
#             border=f"2px solid {rx.color('accent', 7)}",
#             border_radius="25px",
#         ),
#     )

# def card_mostrar_imagen(archivo_):
#     return rx.image(src=rx.get_upload_url(f"./{archivo_.nombre}.{archivo_.extension}"), width="auto",height="auto" )