import reflex as rx
from ..backend.backend import State
#from ..backend.data_items import teams_dict, position_dict, college_dict
from .item_badges import _selected_item_badge, _unselected_item_badge

from ..views.tabla_usuarios import main_table
from ..views.card_reporte_estudiantes import contenedor_reporte_seleccion_estudiantes
from ..views.card_reporte_cursos_por_mes import contenedor_lista_de_cursos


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

def _items_selector_(item: str, items_dict: dict) -> rx.Component:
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


def reportes_selector() -> rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=_accordion_header_stat("shield-half", "Estudiantes", "teams"),
            #content=_items_selector("teams", teams_dict),
            content=contenedor_reporte_seleccion_estudiantes(),
            #contenedor_reporte_seleccion_estudiantes
            #content=main_table(),
            value="teams",
        ),
        rx.accordion.item(
            header=_accordion_header_stat("person-standing", "Cursos", "positions"),
            content=contenedor_lista_de_cursos(),
            value="positions",
        ),
        rx.accordion.item(
            header=_accordion_header_stat("graduation-cap", "Certificados", "colleges"),
            content=_items_selector("colleges", college_dict),
            value="colleges",
        ),
        rx.accordion.item(
            header=_accordion_header("user", "Docentes"),
            content=_age_selector(),
            value="age",
        ),
        rx.accordion.item(
            header=_accordion_header("dollar-sign", "Pagos"),
            content=_salary_selector(),
            value="salary",
        ),
        collapsible=True,
        default_value="teams",
        type="single",
        variant="ghost",
        width="100%",
    )
