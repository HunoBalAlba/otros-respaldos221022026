"""The profile page."""

from ..templates import template
#from ..components.profile_input import profile_input

import reflex as rx
from ..views.navbar_user import navbar_lasin

from ..backend.login_state import LoginState
from ..views.table import main_table
#from ..views.email import email_gen_ui
from ..views.stats_cards import stats_card_estudiante
from ..backend.panel_administrador_state import PanelAdministradorState

from ..backend.tabla_certificados_estudiante_state import TableCertificadosEstudianteState
from ..views.tabla_certificados_estudiante import main_table_certificados_estudiante

from ..components.tab_trigger import _tabs_trigger
from .settings import settings

class Profile(rx.Base):
    name: str = ""
    email: str = ""
    notifications: bool = True


class ProfileState(rx.State):
    profile: Profile = Profile(name="Admin", email="", notifications=True)

    def handle_submit(self, form_data: dict):
        self.profile = Profile(**form_data)
        return rx.toast.success(
            "Profile updated successfully", position="top-center"
        )

    def toggle_notifications(self):
        self.profile.notifications = not self.profile.notifications
#rx.heading("Bienvenido a la pagina del estudiante", size="5"),
        

def cards_para_estudiantes()->rx.Component:
    return rx.grid(
        rx.cond(
            PanelAdministradorState.carga_pendiente,
            rx.fragment(),
            rx.fragment(
                rx.foreach(
                    PanelAdministradorState.dic_cursos_con_estudiante.keys(),
                    #lambda llaves:card_cursos_publicas(),
                    # lambda llaves:stats_card_admin(
                    lambda llaves:stats_card_estudiante(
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

def pagina_estudiante()->rx.Component:
    return rx.vstack(
        
        rx.flex(
            rx.box(cards_para_estudiantes(), width=["100%", "100%", "100%", "60%"]),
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

def _tabs_trigger_e_c(text: str, icon: str, value: str):
    return rx.tabs.trigger(
        rx.hstack(
        #rx.hstack(
            rx.icon(icon, size=24),
            #rx.icon(icon, size=24),
            rx.heading(text, size="5"),
            #rx.heading(text, size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        value=value,
        on_click=TableCertificadosEstudianteState.load_entries_detalle_certificado_de_estudiantes(LoginState.id_estudiante_login)
    )

@template(route="/index_e", title="Estudiante")
def index_e() -> rx.Component:
    """The profile page.

    Returns:
        The UI for the profile page.
    """
    return rx.vstack(
        navbar_lasin(),
        rx.cond(
            LoginState.tipo_usuario=='e',
            rx.fragment(
                
                rx.tabs.root(
                    rx.tabs.list(
                        _tabs_trigger("Panel", "home", value="panel"),
                        #_tabs_trigger("Mis Cursos", "notebook-pen", value="mc"),
                        _tabs_trigger_e_c("Mis Cursos","notebook-pen", value="mc"),
                        # _tabs_trigger("Horario", "calendar-range", value="horario"),
                        _tabs_trigger("Apariencia", "wrench", value="apa"),
                        #_tabs_trigger("Estadisticas", "bar-chart-3", value="stats"),
                    ),
                    rx.tabs.content(
                        #Contenedor_panel_cursos(),
                        pagina_estudiante(),
                        #main_table(),
                        #on_load=TableCertificadosEstudianteState.load_entries_detalle_certificado_de_estudiantes('13')
                        margin_top="1em",
                        value="panel",
                    ),
                    rx.tabs.content(
                        main_table_certificados_estudiante(),
                        margin_top="1em",
                        value="mc",
                    ),
                    
                    rx.tabs.content(
                        settings(),
                        margin_top="1em",
                        value="apa",
                    ),
                    # rx.tabs.content(
                    #      #es_borrado
                    #      #fecha_borrado
                        
                    #     stats_ui(),
                    #     margin_top="1em",
                    #     value="stats",
                    # ),
                    default_value="panel",
                    width="100%",
                ),
            ),
            #rx.image(src="/logo_lasin.svg", height="10em"),
            rx.fragment(
                rx.center(
                    rx.image(src="/nerd-radar-nerd.gif", height="100%"),
                    #background_color="var(--plum-3)",
                    background_color="black",
                    border_radius="10px",
                    width="100%",
                    margin="16px",
                    padding="16px",
                    on_click=rx.redirect("/")
                ),
                
            ),
        ),
        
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
                #main_table_certificados_estudiante(),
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
