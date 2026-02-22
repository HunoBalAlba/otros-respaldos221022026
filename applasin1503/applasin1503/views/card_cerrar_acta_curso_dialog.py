import reflex as rx
from ..model.detalle_estudiante_inscrito_model import DetalleEstudianteInscrito

class User(rx.Model, table=True):
    """The user model."""

    name: str
    email: str


class CerrarActaCursoState(rx.State):
    current_user: User = User()

    lista_estudiantes_inscritos: list[DetalleEstudianteInscrito] = []

    @rx.event
    def add_user_to_db(self, form_data: dict):
        self.current_user = form_data
        ### Uncomment the code below to add your data to a database ###
        # with rx.session() as session:
        #     if session.exec(
        #         select(User).where(user.email == self.current_user["email"])
        #     ).first():
        #         return rx.window_alert("User with this email already exists")
        #     session.add(User(**self.current_user))
        #     session.commit()

        return rx.toast.info(
            f"User {self.current_user['name']} has been added.",
            position="bottom-right",
        )


# def index() -> rx.Component:
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.button(
#                 rx.icon("plus", size=26),
#                 rx.text("Add User", size="4"),
#             ),
#         ),
#         rx.dialog.content(
#             rx.dialog.title(
#                 "Add New User",
#             ),
#             rx.dialog.description(
#                 "Fill the form with the user's info",
#             ),
#             rx.form(
#                 rx.flex(
#                     rx.input(
#                         placeholder="User Name", name="name"
#                     ),
#                     rx.input(
#                         placeholder="user@reflex.dev",
#                         name="email",
#                     ),
#                     rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "Cancel",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         rx.dialog.close(
#                             rx.button(
#                                 "Submit", type="submit"
#                             ),
#                         ),
#                         spacing="3",
#                         justify="end",
#                     ),
#                     direction="column",
#                     spacing="4",
#                 ),
#                 on_submit=State.add_user_to_db,
#                 reset_on_submit=False,
#             ),
#             max_width="450px",
#         ),
#     )