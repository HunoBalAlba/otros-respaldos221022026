"""The overview page of the app."""

import reflex as rx
from .. import styles
from ..templates import template
#from ..views.stats_cards import stats_cards
# from ..views import (
#     users_chart,
#     revenue_chart,
#     orders_chart,
#     area_toggle,
#     pie_chart,
#     timeframe_select,
#     StatsState,
# )
#from ..views import adquisition
from ..components.notification import notification
#from ..components import card
#from .profile import ProfileState
from ..backend.panel_administrador_state import PanelAdministradorState

from ..views.stats_cards import stats_card_todo

from ..views.navbar_user import navbar_lasin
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


# def tab_content_header() -> rx.Component:
#     return rx.hstack(
#         _time_data(),
#         area_toggle(),
#         align="center",
#         width="100%",
#         spacing="4",
#     )
def cards_para_todo_publico()->rx.Component:
    return rx.grid(
        rx.cond(
            PanelAdministradorState.carga_pendiente,
            rx.fragment(),
            rx.fragment(
                rx.foreach(
                    PanelAdministradorState.dic_cursos_con_estudiante.keys(),
                    #lambda llaves:card_cursos_publicas(),
                    # lambda llaves:stats_card_admin(
                    lambda llaves:stats_card_todo(
                        id_curso=llaves,
                        stat_name=f"{llaves}",
                        value=12,
                        prev_value=25,
                        icon="users",
                        icon_color="blue",
                        detalle_c=PanelAdministradorState.dic_detalle_curso[llaves]
                    ),
                ),
            ),
        ),
         
        # rx.cond(
        #     PanelAdministradorState.carga_pendiente,
        #     rx.fragment(),
        #     rx.fragment(
        #         rx.foreach(
        #     PanelAdministradorState.dic_cursos_con_estudiante.keys(),
        #     lambda llaves:stats_card_admin(
        #     #lambda llaves:stats_card_admin(
        #         id_curso=llaves,
        #         stat_name=f"{llaves}",
        #         value=12,
        #         prev_value=25,
        #         icon="users",
        #         icon_color="blue",
        #         detalle_c=PanelAdministradorState.dic_detalle_curso[llaves]
        #     ),
        # ),
        #     ),
        # ),

        gap="1rem",
        grid_template_columns=[
            "1fr",
            "repeat(1, 1fr)",
            #"repeat(1, 1fr)",
            "repeat(2, 1fr)",
            #"repeat(2, 1fr)",
            #"repeat(3, 1fr)",
            #"repeat(3, 1fr)",
            #"repeat(4, 1fr)",
        ],
        #flex_wrap="wrap",
        width="100%",
    )
    
def pagina_admin()->rx.Component:
    return rx.vstack(
        
        rx.flex(
            rx.box(cards_para_todo_publico(), width=["100%", "100%", "100%", "60%"]),
            email_gen_ui(),
            spacing="6",
            width="100%",
            flex_direction=["column", "column", "column", "row"],
        ),
        # height="100vh",
        # bg=rx.color("accent", 1),
         width="100%",
        # spacing="6",
        # padding_x=["1.5em", "1.5em", "3em"],
        # padding_y=["1em", "1em", "2em"],
    )
#@rx.page  #
#from ..backend.panel_administrador_state import PanelAdministradorState

#@template(route="/", title="Overview", on_load=StatsState.randomize_data)
@template(route="/", title="Overview",on_load=PanelAdministradorState.cargar_dic_estudiantes_por_cursos_actuales)
def index_p() -> rx.Component:
    """The overview page.

    Returns:
        The UI for the overview page.
    """
    return rx.vstack(
        navbar_lasin(),
        pagina_admin(),
        ######
        # rx.flex(
        #     rx.box(cards_para_administradores_(), width=["100%", "100%", "100%", "60%"]),
        #     email_gen_ui(),
        #     spacing="6",
        #     width="100%",
        #     flex_direction=["column", "column", "column", "row"],
        # ),
        # height="100vh",
        # bg=rx.color("accent", 1),
        # width="100%",
        # spacing="6",
        # padding_x=["1.5em", "1.5em", "3em"],
        # padding_y=["1em", "1em", "2em"],
        ##########

        #stats_cards(),
        # card(
        #     rx.hstack(
        #         tab_content_header(),
        #         rx.segmented_control.root(
        #             rx.segmented_control.item("Users", value="users"),
        #             rx.segmented_control.item("Revenue", value="revenue"),
        #             rx.segmented_control.item("Orders", value="orders"),
        #             margin_bottom="1.5em",
        #             default_value="users",
        #             on_change=StatsState.set_selected_tab,
        #         ),
        #         width="100%",
        #         justify="between",
        #     ),
        #     rx.match(
        #         StatsState.selected_tab,
        #         ("users", users_chart()),
        #         ("revenue", revenue_chart()),
        #         ("orders", orders_chart()),
        #     ),
        # ),
        # rx.grid(
        #     card(
        #         rx.hstack(
        #             rx.hstack(
        #                 rx.icon("user-round-search", size=20),
        #                 rx.text("Visitors Analytics", size="4", weight="medium"),
        #                 align="center",
        #                 spacing="2",
        #             ),
        #             timeframe_select(),
        #             align="center",
        #             width="100%",
        #             justify="between",
        #         ),
        #         pie_chart(),
        #     ),
        #     card(
        #         rx.hstack(
        #             rx.icon("globe", size=20),
        #             rx.text("Acquisition Overview", size="4", weight="medium"),
        #             align="center",
        #             spacing="2",
        #             margin_bottom="2.5em",
        #         ),
        #         rx.vstack(
        #             adquisition(),
        #         ),
        #     ),
        #     gap="1rem",
        #     grid_template_columns=[
        #         "1fr",
        #         "repeat(1, 1fr)",
        #         "repeat(2, 1fr)",
        #         "repeat(2, 1fr)",
        #         "repeat(2, 1fr)",
        #     ],
        #     width="100%",
        # ),
        # spacing="8",
        # width="100%",
        spacing="7",
        width="100%",
    )

def options():
    return rx.vstack(
        rx.vstack(
            rx.heading("Length limit: n", size="5"),
            rx.slider(
                min=500,
                max=1500,
                default_value=1000,
                step=25,
                size="2",
                #on_change=State.set_length,
            ),
            width="100%",
        ),
        rx.vstack(
            rx.heading("Choose a tone", size="5"),
            rx.select(
                items=[
                    "😊 Formal",
                    "😎 Casual",
                    "😀 Friendly",
                    "🧐 Convincing",
                    "🙏 Humble",
                    "😰 Urgent",
                    "😂 Humorous",
                ],
                default_value="😊 Formal",
                size="3",
                #on_change=State.set_tone,
            ),
            width="100%",
        ),
        spacing="5",
        width="100%",
    )

def email_box():
    return rx.box(
        rx.scroll_area(
            rx.icon_button(
                rx.icon("copy"),
                variant="soft",
                color_scheme="gray",
                size="2",
                on_click=[
                    rx.set_clipboard("Click 'Generate Email' to generate a personalized sales email."),
                    rx.toast.info("Copied to clipboard"),
                ],
                cursor="pointer",
                position="absolute",
                bottom="1px",
                right="1px",
                z_index="10",
            ),
            #rx.text(State.email_content_data, line_height="1.75"),
            type="auto",
            scrollbars="vertical",
            height="100%",
            position="relative",
        ),
        width="100%",
        height=["200px", "200px", "250px"],
    )

def email_gen_ui():
    return (
        rx.card(
            rx.flex(
                email_box(),
                rx.divider(),
                options(),
                flex_direction=[
                    "column-reverse",
                    "column-reverse",
                    "column-reverse",
                    "column",
                ],
                padding=["0.5em", "0.5em", "1em"],
                spacing="5",
            ),
            width=["100%", "100%", "100%", "40%"],
        ),
    )
