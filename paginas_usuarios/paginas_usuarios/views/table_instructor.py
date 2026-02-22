import reflex as rx

from ..backend.backend_usuario import Instructor, InstructorState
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


def _show_instructor_obj(instructor_obj: Instructor, index: int) -> rx.Component:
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
        rx.table.row_header_cell(instructor_obj.correo),
        #rx.table.cell(item_badge(instructor_obj.team, teams_dict)),
        rx.table.cell(instructor_obj.contrasena),
        #rx.table.cell(item_badge(instructor_obj.position, position_dict)),
        #rx.table.cell(instructor_obj.age),
        # rx.table.cell(instructor_obj.height),
        # rx.table.cell(instructor_obj.weight),
        # rx.table.cell(instructor_obj.college),
        # rx.table.cell(instructor_obj.salary),
        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )


def _pagination_view() -> rx.Component:
    return (
        rx.hstack(
            rx.text(
                "Page ",
                rx.code(InstructorState.page_number),
                f" of {InstructorState.total_pages}",
                justify="end",
            ),
            rx.hstack(
                rx.icon_button(
                    rx.icon("chevrons-left", size=18),
                    on_click=InstructorState.first_page,
                    opacity=rx.cond(InstructorState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(InstructorState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-left", size=18),
                    on_click=InstructorState.prev_page,
                    opacity=rx.cond(InstructorState.page_number == 1, 0.6, 1),
                    color_scheme=rx.cond(InstructorState.page_number == 1, "gray", "accent"),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevron-right", size=18),
                    on_click=InstructorState.next_page,
                    opacity=rx.cond(InstructorState.page_number == InstructorState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        InstructorState.page_number == InstructorState.total_pages, "gray", "accent"
                    ),
                    variant="soft",
                ),
                rx.icon_button(
                    rx.icon("chevrons-right", size=18),
                    on_click=InstructorState.last_page,
                    opacity=rx.cond(InstructorState.page_number == InstructorState.total_pages, 0.6, 1),
                    color_scheme=rx.cond(
                        InstructorState.page_number == InstructorState.total_pages, "gray", "accent"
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


def main_table_instructor() -> rx.Component:
    return rx.fragment(
        rx.flex(
            rx.cond(
                InstructorState.sort_reverse,
                rx.icon(
                    "arrow-down-z-a",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=InstructorState.toggle_sort,
                ),
                rx.icon(
                    "arrow-down-a-z",
                    size=28,
                    stroke_width=1.5,
                    cursor="pointer",
                    on_click=InstructorState.toggle_sort,
                ),
            ),
            rx.select(
                [
                    "correo",
                    # "team",
                    # "number",
                    # "position",
                    # "age",
                    # "height",
                    # "weight",
                    # "college",
                    # "salary",
                ],
                placeholder="ordenar por: Correo",
                size="3",
                on_change=InstructorState.set_sort_value,
            ),
            rx.input(
                rx.input.slot(rx.icon("search")),
                rx.input.slot(
                    rx.icon("x"),
                    justify="end",
                    cursor="pointer",
                    on_click=InstructorState.setvar("search_value", ""),
                    display=rx.cond(InstructorState.search_value, "flex", "none"),
                ),
                value=InstructorState.search_value,
                placeholder="Buscar aquí...",
                size="3",
                max_width="250px",
                width="100%",
                variant="surface",
                color_scheme="gray",
                on_change=InstructorState.set_search_value,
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
                    _header_cell("Correo", "square-user-round"),
                    _header_cell("Contraseña", "shield-half"),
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
                    InstructorState.get_current_page,
                    lambda instructor_obj, index: _show_instructor_obj(instructor_obj, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        _pagination_view(),
    )
