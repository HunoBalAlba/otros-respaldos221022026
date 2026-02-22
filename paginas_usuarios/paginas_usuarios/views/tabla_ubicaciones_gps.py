import reflex as rx

from ..backend.backend_ubicaciones_gps import UbicacionGps, UbicacionGpsState
from ..components.form_field import form_field
from ..components.gender_badges import gender_badge


def _header_cell(text: str, icon: str):
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            spacing="2",
        ),
    )
def verificar_ubicacion_ocupada(ubicacio_gpss:UbicacionGps)->bool:
            if str(ubicacio_gpss.id) in UbicacionGpsState.lista_ubicaciones_ocupadas:
                print(" falseeeeee")
                return False
            else:
                print(" true")
                return True

def _show_laboratorios(ubicaion_gps: UbicacionGps):
    """Show a Laboratorio in a table row."""
    #fecha_hora=ubicaion_gps.fecha_hora_registro.strftime("%Y-%m-%d %H:%M:%S")
    return rx.table.row(
        rx.table.row_header_cell(ubicaion_gps.latitud),
        rx.table.cell(ubicaion_gps.longitud),
        rx.table.cell(ubicaion_gps.fecha_hora_registro),
        rx.table.cell(ubicaion_gps.descripcion),
        # rx.table.cell(
        #     rx.match(
        #         user.gender,
        #         ("Male", gender_badge("Male")),
        #         ("Female", gender_badge("Female")),
        #         ("Other", gender_badge("Other")),
        #         gender_badge("Other"),
        #     )
        # ),
        # rx.table.cell(user.location),
        # rx.table.cell(user.job),
        # rx.table.cell(user.salary),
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
                _update_ubicacion_gps_dialog(ubicaion_gps),
                rx.cond(
                    ubicaion_gps.esta_usado==False,
                    rx.fragment(
                        _delete_Ubicacion_gps_dialog(ubicaion_gps),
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
            )
        ),
        style={"_hover": {"bg": rx.color("accent", 2)}},
        align="center",
    )


def _add_ubicaciones_gps_button() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=26),
                rx.text("Add ubicaciones_gps", size="4", display=["none", "none", "block"]),
                size="3",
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
                        "ubicaciones_gps Onboarding",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Fill the form with the ubicaciones_gps's info",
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
                            # Name
                            # form_field(
                            #     "Latitud",
                            #     "-16.50485807392407",
                            #     "text",
                            #     "latitud",
                            #     "user",
                            # ),
                            # Location
                            form_field(
                                "Ubicacion GPS",
                                "-16.50485807392407,-68.12976018156498",
                                "text",
                                "ubi_gps",
                                "map-pinned",
                            ),
                            # flex_direction=[
                            #     "column",
                            #     "row",
                            #     "row",
                            # ],
                            # spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            # # Email
                            # form_field(
                            #     "Email", "user@reflex.dev", "email", "email", "mail"
                            # ),
                            # Job
                            # #rx.vstack(
                            #     rx.hstack(
                            #         rx.icon(tag="briefcase", size=16, stroke_width=1.5),
                            #         rx.form.label("Descripcion"),
                            #         align="center",
                            #         spacing="2",
                            #     ),
                            #     rx.text_area(
                            #         name="descripcion",
                            #         #placeholder="Describir la ubicacion gps",
                            #     ),
                            # #),
                            form_field(
                                "Descripcion", "Describir la ubicacion gps", "text", "descripcion", "briefcase"
                            ),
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
                        rx.form.submit(
                            rx.dialog.close(
                                rx.button("Agregar Ubicacion GPS"),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=UbicacionGpsState.add_ubicacion_gps_to_db,
                    reset_on_submit=False,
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


def _update_ubicacion_gps_dialog(ubicacion_gps):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("square-pen", size=22),
                color_scheme="green",
                size="2",
                variant="outline",
                on_click=lambda: UbicacionGpsState.get_ubicacion(ubicacion_gps),
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.badge(
                    rx.icon(tag="square-pen", size=34),
                    color_scheme="blue",
                    radius="full",
                    padding="0.65rem",
                ),
                rx.vstack(
                    rx.dialog.title(
                        "Editar laboratubicacion_gpsorio",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Editar ubicacion_gps info",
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
                            # Name
                            form_field(
                                "Ubicacion GPS",
                                "-16.50485807392407,-68.12976018156498",
                                "text",
                                "ubi_gps",
                                "map-pinned",
                                f"{ubicacion_gps.latitud},{ubicacion_gps.longitud}",
                            ),
                            # Location
                            # form_field(
                            #     "Longitud",
                            #     "latitud",
                            #     "text",
                            #     "longitud",
                            #     "map-pinned",
                            #     ubicacion_gps.longitud,
                            # ),
                            # flex_direction=[
                            #     "column",
                            #     "row",
                            #     "row",
                            # ],
                            # spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            form_field(
                                "Descripcion",
                                "describir ubicacion gps",
                                "text",
                                "descripcion",
                                "briefcase",
                                ubicacion_gps.descripcion,
                            ),
                            
                            spacing="3",
                            width="100%",
                        ),
                       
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
                                rx.button("Actualizar Ubicacion Gps"),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=UbicacionGpsState.update_ubicacion_gps_to_db,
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

def _delete_Ubicacion_gps_dialog(ubicacion_gps):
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
                        "Eliminar Ubicacion Gps",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Eliminar Ubicacion Gps info",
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
                        rx.dialog.close(
                            rx.button(
                                "Cancel",
                                variant="soft",
                                color_scheme="gray",
                            ),
                        ),
                        rx.form.submit(
                            rx.dialog.close(
                                rx.button("Eliminar Ubicacion Gps",on_click=UbicacionGpsState.delete_ubicacion_gps(ubicacion_gps)),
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

def main_table_ubicaciones():
    return rx.fragment(
        rx.flex(
            _add_ubicaciones_gps_button(),
            rx.spacer(),
            rx.cond(
                UbicacionGpsState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=UbicacionGpsState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=UbicacionGpsState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "fecha_hora_registro",
                    "descripcion",
                ],
                placeholder="Ordenar por: Descripcion",
                size="3",
                on_change=lambda sort_value: UbicacionGpsState.sort_values(sort_value),
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                placeholder="Buscar...",
                size="3",
                max_width="225px",
                width="100%",
                variant="surface",
                on_change=lambda value: UbicacionGpsState.filter_values(value),
            ),
            justify="end",
            align="center",
            spacing="3",
            wrap="wrap",
            width="100%",
            padding_bottom="1em",
        ),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    _header_cell("latitud", "square-user-round"),
                    _header_cell("longitud", "mail"),
                    _header_cell("fecha_hora_registro", "person-standing"),
                    _header_cell("descripcion", "user-round"),
                    # _header_cell("Location", "map-pinned"),
                    # _header_cell("Job", "briefcase"),
                    # _header_cell("Salary", "dollar-sign"),
                    _header_cell("Acciones", "cog"),
                ),
            ),
            rx.table.body(rx.foreach(UbicacionGpsState.ubicaciones, _show_laboratorios)),
            variant="surface",
            size="3",
            width="100%",
        ),
    )
