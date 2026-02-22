import reflex as rx
#from ..views.tabla_usuarios import main_table
from ..views.tabla_usuarios import main_table





from .. import styles

from ..views.stats_cards import stats_cards
from ..views.charts import (
    users_chart,
    revenue_chart,
    orders_chart,
    area_toggle,
    pie_chart,
    timeframe_select,
    StatsState,
)
from ..views.adquisition_view import adquisition
from ..components.notification import notification
from ..components.card import card
from .profile import ProfileState
import datetime


def _time_data() -> rx.Component:
    return rx.hstack(
        rx.tooltip(
            rx.icon("info", size=20),
            content=f"{(datetime.datetime.now() - datetime.timedelta(days=30)).strftime('%b %d, %Y')} - {datetime.datetime.now().strftime('%b %d, %Y')}",
        ),
        rx.text("Last 30 days", size="4", weight="medium"),
        align="center",
        spacing="2",
        display=["none", "none", "flex"],
    )


def tab_content_header() -> rx.Component:
    return rx.hstack(
        _time_data(),
        area_toggle(),
        align="center",
        width="100%",
        spacing="4",
    )


#@template(route="/", title="Overview", on_load=StatsState.randomize_data)
def panel_de_cursos_del_mes() -> rx.Component:
    """The overview page.

    Returns:
        The UI for the overview page.
    """
    return rx.vstack(
        
        #stats_cards(),
        card(
            rx.hstack(
                tab_content_header(),
                rx.segmented_control.root(
                    rx.segmented_control.item("Users", value="users"),
                    rx.segmented_control.item("Revenue", value="revenue"),
                    rx.segmented_control.item("Orders", value="orders"),
                    margin_bottom="1.5em",
                    default_value="users",
                    on_change=StatsState.set_selected_tab,
                ),
                width="100%",
                justify="between",
            ),
            rx.match(
                StatsState.selected_tab,
                ("users", users_chart()),
                ("revenue", revenue_chart()),
                ("orders", orders_chart()),
            ),
        ),
        rx.grid(
            card(
                rx.hstack(
                    rx.hstack(
                        rx.icon("user-round-search", size=20),
                        rx.text("Visitors Analytics", size="4", weight="medium"),
                        align="center",
                        spacing="2",
                    ),
                    timeframe_select(),
                    align="center",
                    width="100%",
                    justify="between",
                ),
                pie_chart(),
            ),
            card(
                rx.hstack(
                    rx.icon("globe", size=20),
                    rx.text("Acquisition Overview", size="4", weight="medium"),
                    align="center",
                    spacing="2",
                    margin_bottom="2.5em",
                ),
                rx.vstack(
                    adquisition(),
                ),
            ),
            gap="1rem",
            grid_template_columns=[
                "1fr",
                "repeat(1, 1fr)",
                "repeat(2, 1fr)",
                "repeat(2, 1fr)",
                "repeat(2, 1fr)",
            ],
            width="100%",
        ),
        spacing="8",
        width="100%",
    )



def accordion_cursos_del_mes(mes:str,)->rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=mes,
            content=rx.vstack(
                panel_de_cursos_del_mes(),
                main_table(),
            ),
        ),
        
        collapsible=True,
        width="100%",
        type="multiple",
        variant="ghost",
        #variant="outline",
    )

def mostrar_todos_los_cursos_por_mes():
    return rx.vstack(
       
            seleccionar_año(),
            #rx.form.root(
            #    rx.flex(
            #            form_field(
            #                "elija unafecha específica", "", "date", "event_date"
            #            ),
            #            
            #        direction="column",
            #        spacing="2",
            #    ),
            #),
        
        accordion_cursos_del_mes("Enero"),
        accordion_cursos_del_mes("Febrero"),
        accordion_cursos_del_mes("Marzo"),
        accordion_cursos_del_mes("Abril"),
        
    )

def form_field(    label: str, placeholder: str, type: str, name: str) -> rx.Component:
    return rx.form.field(
        rx.flex(
            rx.form.label(label),
            rx.form.control(
                rx.input(
                    placeholder=placeholder, type=type
                ),
                as_child=True,
            ),
            direction="column",
            spacing="1",
        ),
        name=name,
        width="100%",
    )




def seleccionar_año()->rx.Component:
    return rx.select(
        ["2020", "2021", "2022", "2023", "2024"],
        default_value="2024",
    )
