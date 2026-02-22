import reflex as rx

from ..backend.backend_institucion import Institucion,InstitucionState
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

def _show_instituciones(institucion_: Institucion):
    """Show a Laboratorio in a table row."""
    #fecha_hora=institucion_.fecha_hora_registro.strftime("%Y-%m-%d %H:%M:%S")
    return rx.table.row(
        rx.table.row_header_cell(institucion_.nombre_institucion),
        rx.table.cell(institucion_.sigla_institucion),
        rx.table.cell(institucion_.celular),
        #rx.table.cell(institucion_.descripcion),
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
                _update_institucion__dialog(institucion_),
                rx.cond(
                    True,#institucion_.esta_usado==False,
                    rx.fragment(
                        _delete_institucion__dialog(institucion_),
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


def _add_institucion_button() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=26),
                rx.text("Agregar Institucion ", size="4", display=["none", "none", "block"]),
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
                        "Instituciones Onboarding",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Fill the form with the instituciones info",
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
                                "Universidad",
                                "Universidad",
                                "text",
                                "universidad",
                                "user",
                            ),
                            # Location
                            form_field(
                                "Facultad",
                                "Facultad",
                                "text",
                                "facultad",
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
                            # Name
                            form_field(
                                "Carrera",
                                "Carrera",
                                "text",
                                "carrera",
                                "user",
                            ),
                            # Location
                            form_field(
                                "Nombre de la Institucion",
                                "Nombre de la institucion",
                                "text",
                                "nombre_institucion",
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
                            # Name
                            form_field(
                                "Sigla de la institucion",
                                "Sigla de la institucion",
                                "text",
                                "sigla_institucion",
                                "user",
                            ),
                            # Location
                            form_field(
                                "Celular",
                                "71234565",
                                "number",
                                "celular",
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
                            # Name
                            form_field(
                                "Correo electronico",
                                "coreo@gmail.com",
                                "mail",
                                "correo",
                                "user",
                            ),
                            # Location
                            form_field(
                                "Direccion",
                                "Direccion",
                                "text",
                                "direccion",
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
                            
                            form_field(
                                "Detalle", "detalle", "text", "detalle", "briefcase"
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
                                rx.button("Agregar Institucion "),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=InstitucionState.add_institucion_to_db,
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


def _update_institucion__dialog(institucion_):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("square-pen", size=22),
                color_scheme="green",
                size="2",
                variant="outline",
                on_click=lambda: InstitucionState.get_institucion(institucion_),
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
                        "Editar institucion",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Editar institucion info",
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
                                "Universidad",
                                "Universidad",
                                "text",
                                "universidad",
                                "user",
                                institucion_.universidad
                            ),
                            # Location
                            form_field(
                                "Facultad",
                                "Facultad",
                                "text",
                                "facultad",
                                "map-pinned",
                                institucion_.facultad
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
                            # Name
                            form_field(
                                "Carrera",
                                "Carrera",
                                "text",
                                "carrera",
                                "user",
                                institucion_.carrera
                            ),
                            # Location
                            form_field(
                                "Nombre de la Institucion",
                                "Nombre de la institucion",
                                "text",
                                "nombre_institucion",
                                "map-pinned",
                                institucion_.nombre_institucion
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
                            # Name
                            form_field(
                                "Sigla de la institucion",
                                "Sigla de la institucion",
                                "text",
                                "sigla_institucion",
                                "user",
                                institucion_.sigla_institucion
                            ),
                            # Location
                            form_field(
                                "Celular",
                                "71234565",
                                "number",
                                "celular",
                                "map-pinned",
                                institucion_.celular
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
                            # Name
                            form_field(
                                "Correo electronico",
                                "coreo@gmail.com",
                                "mail",
                                "correo",
                                "user",
                                institucion_.correo
                            ),
                            # Location
                            form_field(
                                "Direccion",
                                "Direccion",
                                "text",
                                "direccion",
                                "map-pinned",
                                institucion_.direccion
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
                            
                            form_field(
                                "Detalle", "detalle", "text", "detalle", "briefcase",
                                institucion_.detalle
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
                                rx.button("Actualizar Institución"),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=InstitucionState.update_institucion_to_db,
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

def _delete_institucion__dialog(institucion_):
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
                        "Eliminar institucion",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Eliminar institucion info",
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
                card_ver_Institucion(institucion_),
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
                                rx.button("Eliminar Institucion",on_click=InstitucionState.delete_institucion(institucion_)),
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

def main_table_Institucion():
    return rx.fragment(
        rx.flex(
            _add_institucion_button(),
            rx.spacer(),
            rx.cond(
                InstitucionState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=InstitucionState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=InstitucionState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "nombre_institucion",
                    "sigla_institucion",
                    "celular",
                ],
                placeholder="Ordenar por: Nombre institucion",
                size="3",
                on_change=lambda sort_value: InstitucionState.sort_values(sort_value),
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                placeholder="Buscar...",
                size="3",
                max_width="225px",
                width="100%",
                variant="surface",
                on_change=lambda value: InstitucionState.filter_values(value),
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
                    _header_cell("Sigla", "mail"),
                    #_header_cell("fecha_hora_registro", "person-standing"),
                    _header_cell("Celular", "user-round"),
                    # _header_cell("Location", "map-pinned"),
                    # _header_cell("Job", "briefcase"),
                    # _header_cell("Salary", "dollar-sign"),
                    _header_cell("Acciones", "cog"),
                ),
            ),
            rx.table.body(rx.foreach(InstitucionState.instituciones, _show_instituciones)),
            variant="surface",
            size="3",
            width="100%",
        ),
    )
##################################################
def card_ver_Institucion(institucion_):
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Sigla de la Institucion"),
                rx.data_list.value(
                    rx.badge(
                        f"{institucion_.sigla_institucion}",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Nombre de la Institucion"),
                rx.data_list.value(f"{institucion_.nombre_institucion}"),
            ),
            rx.data_list.item(
                rx.data_list.label("Universidad"),
                rx.data_list.value(f"{institucion_.universidad}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Facultad"),
                rx.data_list.value(f"{institucion_.facultad}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Carrera"),
                rx.data_list.value(f"{institucion_.carrera}"),
                align="center",
            ),
            rx.divider(),
            rx.data_list.item(
                rx.data_list.label("Correo electrónico"),
                rx.data_list.value(f"{institucion_.correo}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Celular"),
                rx.data_list.value(f"{institucion_.celular}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Direccion"),
                rx.data_list.value(f"{institucion_.direccion}"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Detalle"),
                rx.data_list.value(f"{institucion_.detalle}"),
                align="center",
            ),
            
        ),
    ),