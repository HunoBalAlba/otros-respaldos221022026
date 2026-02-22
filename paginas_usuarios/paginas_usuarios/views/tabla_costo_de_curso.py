import reflex as rx

from ..backend.backend_costo_del_curso import Costo,CostoState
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

def _show_laboratorios(costo_del_curso: Costo):
    """Show a Laboratorio in a table row."""
    #fecha_hora=costo_del_curso.fecha_hora_registro.strftime("%Y-%m-%d %H:%M:%S")
    return rx.table.row(
        rx.table.row_header_cell(costo_del_curso.monto),
        rx.table.cell(costo_del_curso.moneda),
        rx.table.cell(costo_del_curso.descripcion),
        #rx.table.cell(costo_del_curso.descripcion),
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
                _update_costo_del_curso_dialog(costo_del_curso),
                rx.cond(
                    True,#costo_del_curso.esta_usado==False,
                    rx.fragment(
                        _delete_costo_del_curso_dialog(costo_del_curso),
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


def _add_costo_de_cursos_button() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=26),
                rx.text("Agregar costo de cursos", size="4", display=["none", "none", "block"]),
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
                        "Agregar costo de curso",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Agregar costos de curso",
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
                                "Monto",
                                "100",
                                "number",
                                "monto",
                                "user",
                            ),
                            # Location
                            form_field(
                                "Moneda",
                                "Bs.",
                                "text",
                                "moneda",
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
                                "Descripcion", "Describir motivo de monto", "text", "descripcion", "briefcase"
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
                                rx.button("Agregar Costo "),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=CostoState.add_costo_to_db,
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


def _update_costo_del_curso_dialog(costo_del_curso):
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.icon_button(
                rx.icon("square-pen", size=22),
                color_scheme="green",
                size="2",
                variant="outline",
                on_click=lambda: CostoState.get_costo(costo_del_curso),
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
                        "Editar costo curso",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Editar costo de curso info",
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
                            # # Name
                            # form_field(
                            #     "Monto",
                            #     "200",
                            #     "text",
                            #     "monto",
                            #     "user",
                            #     costo_del_curso.monto,
                            # ),
                            # # Location
                            form_field(
                                "Monto",
                                "500",
                                "number",
                                "monto",
                                "map-pinned",
                                costo_del_curso.monto.to(str),
                            ),
                            form_field(
                                "Moneda",
                                "Bs.",
                                "text",
                                "moneda",
                                "map-pinned",
                                costo_del_curso.moneda,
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
                                "Descripcion",
                                "describir costo",
                                "text",
                                "descripcion",
                                "briefcase",
                                costo_del_curso.descripcion,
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
                                rx.button("Actualizar costo del curso"),
                            ),
                            as_child=True,
                        ),
                        padding_top="2em",
                        spacing="3",
                        mt="4",
                        justify="end",
                    ),
                    on_submit=CostoState.update_costo_to_db,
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

def _delete_costo_del_curso_dialog(costo_del_curso):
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
                        "Eliminar costo_del_curso",
                        weight="bold",
                        margin="0",
                    ),
                    rx.dialog.description(
                        "Eliminar costo_del_curso info",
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
                card_eliminar_costo(costo_del_curso),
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
                                rx.button("Eliminar Costo del Curso",on_click=CostoState.delete_costo(costo_del_curso)),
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

def main_table_costos():
    return rx.fragment(
        rx.flex(
            _add_costo_de_cursos_button(),
            rx.spacer(),
            rx.cond(
                CostoState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=CostoState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=CostoState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "monto",
                    "moneda",
                    "descripcion",
                ],
                placeholder="Ordenar por: Descripcion",
                size="3",
                on_change=lambda sort_value: CostoState.sort_values(sort_value),
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                placeholder="Buscar...",
                size="3",
                max_width="225px",
                width="100%",
                variant="surface",
                on_change=lambda value: CostoState.filter_values(value),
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
                    _header_cell("Monto", "square-user-round"),
                    _header_cell("Moneda", "mail"),
                    #_header_cell("fecha_hora_registro", "person-standing"),
                    _header_cell("descripcion", "user-round"),
                    # _header_cell("Location", "map-pinned"),
                    # _header_cell("Job", "briefcase"),
                    # _header_cell("Salary", "dollar-sign"),
                    _header_cell("Actions", "cog"),
                ),
            ),
            rx.table.body(rx.foreach(CostoState.costos, _show_laboratorios)),
            variant="surface",
            size="3",
            width="100%",
        ),
    )
##################################################
def card_eliminar_costo(costo_del_curso):
    return rx.card(
        rx.data_list.root(
            # rx.data_list.item(
            #     rx.data_list.label("Status"),
            #     rx.data_list.value(
            #         rx.badge(
            #             "Authorized",
            #             variant="soft",
            #             radius="full",
            #         )
            #     ),
            #     align="center",
            # ),
            rx.data_list.item(
                rx.data_list.label("Monto"),
                rx.data_list.value(f"{costo_del_curso.moneda} {costo_del_curso.monto}"),
            ),
            rx.data_list.item(
                rx.data_list.label("Descripcion"),
                rx.data_list.value(f"{costo_del_curso.descripcion}"),
                align="center",
            ),
            
        ),
    ),