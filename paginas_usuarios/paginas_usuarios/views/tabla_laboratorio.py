import reflex as rx

from ..backend.backend_laboratorio import Laboratorio, LaboratorioState,LaboratorioUbicacionGps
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


def _show_laboratorios(laboratorio: LaboratorioUbicacionGps,index: int):
    """Show a Laboratorio in a table row."""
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
    return rx.table.row(
        rx.table.row_header_cell(laboratorio.nombre),
        rx.table.cell(laboratorio.cupo),
        rx.table.cell(laboratorio.direccion),
        rx.table.cell(rx.link(
                        f"{laboratorio.descripcion_ubicacion_gps}", href=f"https://www.google.com/maps/search/?api=1&query={laboratorio.latitud_ubicacion_gps}%2C{laboratorio.longitud_ubicacion_gps}"
                    ,is_external=True),),
        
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
                _update_laboratorio_dialog(laboratorio),
                _delete_laboratorio_dialog(laboratorio),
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
        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
        # style={"_hover": {"bg": rx.color("accent", 2)}},
        # align="center",
    )


def _add_laboratorio_button() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=26),
                rx.text("Add Laboratorio", size="4", display=["none", "none", "block"]),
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
                        "Customer Onboarding",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Fill the form with the customer's info",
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
                                "Nombre",
                                "Nombre del laboratorio",
                                "text",
                                "nombre",
                                "user",
                            ),
                            # Location
                            form_field(
                                "Cupo",
                                "Cantidad máxima de estudiantes",
                                "number",
                                "cupo",
                                "map-pinned",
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
                            # # Email
                            # form_field(
                            #     "Email", "user@reflex.dev", "email", "email", "mail"
                            # ),
                            # Job
                            form_field(
                                "Direccion", "Direccion del establecimiento", "text", "direccion", "briefcase"
                            ),
                            spacing="3",
                            width="100%",
                        ),
                        # ubicacion
                        rx.vstack(
                            rx.hstack(
                                rx.icon("user-round", size=16, stroke_width=1.5),
                                rx.text("Ubicacion GPS"),
                                align="center",
                                spacing="2",
                            ),
                            rx.select(
                                LaboratorioState.lista_ubicaciones,
                                placeholder="Seleccione ubicacion",
                                name="ubicacion",
                                direction="row",
                                as_child=True,
                                required=True,
                                width="100%",
                                #value="" if LaboratorioState.lista_ubicaciones is None else LaboratorioState.lista_ubicaciones[0],
                                default_value=LaboratorioState.valor_ubicacion_por_defecto
                            
                                #default_value="" if LaboratorioState.lista_ubicaciones_dict.values() is None else list(LaboratorioState.lista_ubicaciones_dict.values())[0]
                            ),
                            # rx.button(
                            #     rx.icon("plus", size=26),
                            #     rx.text("Agregar otra Ubicación", size="4", display=["none", "none", "block"]),
                            #     size="3",
                            # ),
                            width="100%",
                        ),
                        # rx.hstack(
                        #     # Age
                        #     form_field(
                        #         "Age",
                        #         "Customer Age",
                        #         "number",
                        #         "age",
                        #         "person-standing",
                        #     ),
                        #     # Salary
                        #     form_field(
                        #         "Salary",
                        #         "Customer Salary",
                        #         "number",
                        #         "salary",
                        #         "dollar-sign",
                        #     ),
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
                        rx.form.submit(
                            rx.dialog.close(
                                rx.button("Crear laboratorio"),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=LaboratorioState.add_laboratorio_to_db,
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


def _update_laboratorio_dialog(laboratorio:LaboratorioUbicacionGps):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("square-pen", size=22),
                color_scheme="green",
                size="2",
                #variant="solid",

                variant="outline",
                cursor="pointer",

                on_click=lambda: LaboratorioState.get_laboratorio_ubicacion(laboratorio),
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
                        "Editar laboratorio",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Editar laboratorio info",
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
                                "Nombre",
                                "Nombre del laboratorio",
                                "text",
                                "nombre",
                                "user",
                                laboratorio.nombre,
                            ),
                            # Location
                            form_field(
                                "Cupo",
                                "Cantidad de estudiantes máxima",
                                "number",
                                "cupo",
                                "map-pinned",
                                laboratorio.cupo.to(str),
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
                            # Email
                            form_field(
                                "Direccion",
                                "ubicacion del establecimiento",
                                "text",
                                "direccion",
                                "map-pinned",
                                laboratorio.direccion,
                            ),
                            # Job
                            # form_field(
                            #     "Job",
                            #     "Customer Job",
                            #     "text",
                            #     "job",
                            #     "briefcase",
                            #     user.job,
                            # ),
                            # spacing="3",
                            width="100%",
                        ),
                        # ubicacion
                        rx.vstack(
                            rx.hstack(
                                rx.icon("user-round", size=16, stroke_width=1.5),
                                rx.text("Ubicacion GPS"),
                                align="center",
                                spacing="2",
                            ),
                            rx.select(
                                LaboratorioState.lista_ubicaciones,
                                placeholder="Seleccione ubicacion",
                                name="ubicacion",
                                direction="row",
                                as_child=True,
                                required=True,
                                width="100%",
                                default_value=laboratorio.descripcion_ubicacion_gps
                                #default_value="" if (LaboratorioState.lista_ubicaciones_dict is None or laboratorio.ubicacion_gps_id is None) else LaboratorioState.lista_ubicaciones_dict.get(laboratorio.ubicacion_gps_id)
                                #default_value=LaboratorioState.valor_ubicacion_por_defecto
                                #default_value=LaboratorioState.lista_ubicaciones_dict.get(str(laboratorio.ubicacion_gps_id))
                            ),
                            # rx.button(
                            #     rx.icon("plus", size=26),
                            #     rx.text("Agregar otra Ubicación", size="4", display=["none", "none", "block"]),
                            #     size="3",
                            # ),
                            width="100%",
                        ),
                        # Gender
                        # rx.vstack(
                        #     rx.hstack(
                        #         rx.icon("user-round", size=16, stroke_width=1.5),
                        #         rx.text("Gender"),
                        #         align="center",
                        #         spacing="2",
                        #     ),
                        #     rx.select(
                        #         ["Male", "Female", "Other"],
                        #         default_value=user.gender,
                        #         name="gender",
                        #         direction="row",
                        #         as_child=True,
                        #         required=True,
                        #         width="100%",
                        #     ),
                        #     width="100%",
                        # ),
                        # rx.hstack(
                        #     # Age
                        #     form_field(
                        #         "Age",
                        #         "Customer Age",
                        #         "number",
                        #         "age",
                        #         "person-standing",
                        #         user.age.to(str),
                        #     ),
                        #     # Salary
                        #     form_field(
                        #         "Salary",
                        #         "Customer Salary",
                        #         "number",
                        #         "salary",
                        #         "dollar-sign",
                        #         user.salary.to(str),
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
                                rx.button("Actualizar Laboratorio"),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=LaboratorioState.update_laboratorio_to_db,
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
###########################################

def _delete_laboratorio_dialog(laboratorio):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("trash", size=22),
                #color_scheme="red",
                size="2",
                #variant="solid",
                variant="outline",

                color_scheme="tomato",
                cursor="pointer",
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
                        "Eliminar laboratorio",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Eliminar laboratorio info",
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
                                rx.button("Eliminar Laboratorio",on_click=LaboratorioState.delete_laboratorio(laboratorio)),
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


def main_table_laboratrorio():
    return rx.fragment(
        rx.flex(
            _add_laboratorio_button(),
            rx.spacer(),
            rx.cond(
                LaboratorioState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=LaboratorioState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=LaboratorioState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "nombre",
                    "cupo",
                    "direccion",
                ],
                placeholder="Ordenar por: Nombre",
                size="3",
                on_change=lambda sort_value: LaboratorioState.sort_values(sort_value),
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                placeholder="Buscar...",
                size="3",
                max_width="225px",
                width="100%",
                variant="surface",
                on_change=lambda value: LaboratorioState.filter_values(value),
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
                    _header_cell("Nombre", "square-user-round"),
                    _header_cell("Cupo", "mail"),
                    _header_cell("direccion", "person-standing"),
                    _header_cell("Ubicacion GPS", "user-round"),
                    # _header_cell("Location", "map-pinned"),
                    # _header_cell("Job", "briefcase"),
                    # _header_cell("Salary", "dollar-sign"),
                    _header_cell("Acciones", "cog"),
                ),
            ),
            rx.table.body(
                rx.foreach(
                    LaboratorioState.laboratorios,
                    lambda player, index: _show_laboratorios(player, index),
                )
            ),
            #rx.table.body(rx.foreach(LaboratorioState.laboratorios, _show_laboratorios)),
            variant="surface",
            size="3",
            width="100%",
        ),
    )
