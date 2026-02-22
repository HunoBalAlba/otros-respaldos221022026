import reflex as rx

from ..backend.backend import State
from ..backend.data_items import teams_dict, position_dict, college_dict
#from ..components.item_badges import _selected_item_badge, _unselected_item_badge


from ..components.item_badges import _selected_item_badge, _unselected_item_badge

##############################
def quitar_cursos_del_docente()->rx.Component:
    return rx.box(
        rx.flex(
            _items_selector("positions", Data_items.position_dict),
                mostrar_detalle_quitar_curso_al_instructor(),
                    rx.form.submit(
                        rx.button("Actualizar Inscripción"),
                        as_child=True,
                        #width="100%",
                    ),
                    direction="column",
                    spacing="2",
        ),
        width="100%",
    )
           

def mostrar_detalle_quitar_curso_al_instructor()->rx.Component:
    return rx.card(
        rx.data_list.root(
            rx.data_list.item(
                rx.data_list.label("Tipo de Usuario"),
                rx.data_list.value(
                    rx.badge(
                        "Authorized",
                        variant="soft",
                        radius="full",
                    )
                ),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("ID"),
                rx.data_list.value(rx.code("U-474747")),
            ),
            rx.data_list.item(
                rx.data_list.label("CI"),
                rx.data_list.value(f"vvvvvv"),
                align="center",
            ),
            rx.data_list.item(
                rx.data_list.label("Name"),
                rx.data_list.value(f"dddddd"),
                align="center",
            ),
            
        ),
        width="100%",
    ),

#################33

def _add_all_button(on_click: callable) -> rx.Component:
    return rx.button(
        rx.icon("plus", size=16),
        "Add All",
        variant="soft",
        size="2",
        on_click=on_click,
        color_scheme="green",
        cursor="pointer",
    )


def _clear_button(on_click: callable) -> rx.Component:
    return rx.button(
        rx.icon("trash", size=16),
        "Clear",
        variant="soft",
        size="2",
        on_click=on_click,
        color_scheme="tomato",
        cursor="pointer",
    )


def _random_button(on_click: callable) -> rx.Component:
    return rx.button(
        rx.icon("shuffle", size=16),
        variant="soft",
        size="2",
        on_click=on_click,
        color_scheme="gray",
        cursor="pointer",
    )


def _items_selector(item: str, items_dict: dict) -> rx.Component:
    return rx.vstack(
        rx.flex(
            rx.hstack(
                _add_all_button(State.add_all_selected(item)),
                _clear_button(State.clear_selected(item)),
                _random_button(State.random_selected(item)),
                spacing="2",
                justify="end",
                width="100%",
            ),
            direction="row",
            align="center",
            width="100%",
        ),
        rx.flex(
            rx.foreach(
                State.selected_items[item],
                lambda team: _selected_item_badge(item, items_dict, team),
            ),
            wrap="wrap",
        ),
        rx.divider(),
        rx.flex(
            rx.foreach(
                items_dict, lambda team: _unselected_item_badge(item, items_dict, team)
            ),
            wrap="wrap",
        ),
        width="100%",
    )


def _accordion_header_stat(icon: str, text: str, item: str) -> rx.Component:
    return rx.hstack(
        rx.icon(icon, size=24),
        rx.heading(text + f" ({(State.selected_items[item].length())})", size="5"),
        spacing="2",
        align="center",
        width="100%",
    )


def _accordion_header(icon: str, text: str) -> rx.Component:
    return rx.hstack(
        rx.icon(icon, size=24),
        rx.heading(text, size="5"),
        spacing="2",
        align="center",
        width="100%",
    )


def _age_selector() -> rx.Component:
    return rx.vstack(
        rx.slider(
            default_value=[19, 40],
            min=19,
            variant="soft",
            max=40,
            on_change=State.set_age,
        ),
        rx.hstack(
            rx.badge("Min Age: ", State.age[0]),
            rx.spacer(),
            rx.badge("Max Age: ", State.age[1]),
            width="100%",
        ),
        width="100%",
    )


def _salary_selector() -> rx.Component:
    return rx.vstack(
        rx.slider(
            default_value=[0, 25000000],
            min=0,
            variant="soft",
            max=25000000,
            on_value_commit=State.set_salary,
        ),
        rx.hstack(
            rx.badge("Min Salary: ", State.salary[0]),
            rx.spacer(),
            rx.badge("Max Salary: ", State.salary[1]),
            width="100%",
        ),
        width="100%",
    )
