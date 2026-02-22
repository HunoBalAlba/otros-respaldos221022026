from typing import Dict, List

# import numpy as np
# import pandas as pd
import reflex as rx
from .conexion import engine
# from .data_items import all_items
from ..models.modelos_db import Usuario, Estudiante,Persona,Rol,UsuarioTieneRol
from ..models.modelos_join import PersonaUsuarioEstudiante
#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
nba_csv = "nbastats.csv"


class EstudianteState(rx.State):
    """The app state."""

    estudiantes: list[PersonaUsuarioEstudiante] = []

    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    total_items: int = 0
    offset: int = 0
    limit: int = 12  # Number of rows per page

    # selected_items: Dict[str, List] = (
    #     all_items  # We add all items to the selected items by default
    # )
    # age: tuple[int, int] = (19, 40)
    # salary: tuple[int, int] = (0, 25000000)

    # @rx.event
    # def set_age(self, value: list[int | float]):
    #     self.age = (int(value[0]), int(value[1]))

    # @rx.event
    # def set_salary(self, value: list[int | float]):
    #     self.salary = (int(value[0]), int(value[1]))

    @rx.var(cache=True)
    def filtered_sorted_usuarios(self) -> list[PersonaUsuarioEstudiante]:
        estudiantes = self.estudiantes

        # # Filter usuarios based on selected item
        # if self.sort_value:
        #     if self.sort_value in ["salary", "number"]:
        #         usuarios = sorted(
        #             usuarios,
        #             key=lambda player: float(getattr(player, self.sort_value)),
        #             reverse=self.sort_reverse,
        #         )
        #     else:
        #         usuarios = sorted(
        #             usuarios,
        #             key=lambda player: str(getattr(player, self.sort_value)).lower(),
        #             reverse=self.sort_reverse,
        #         )

        # # Filter usuarios based on search value
        # if self.search_value:
        #     search_value = self.search_value.lower()
        #     usuarios = [
        #         player
        #         for player in usuarios
        #         if any(
        #             search_value in str(getattr(player, attr)).lower()
        #             for attr in [
        #                 "name",
        #                 "team",
        #                 "number",
        #                 "position",
        #                 "age",
        #                 "height",
        #                 "weight",
        #                 "college",
        #                 "salary",
        #             ]
        #         )
        #     ]

        return estudiantes

    @rx.var(cache=True)
    def page_number(self) -> int:
        return (self.offset // self.limit) + 1

    @rx.var(cache=True)
    def total_pages(self) -> int:
        return (self.total_items // self.limit) + (
            1 if self.total_items % self.limit else 0
        )

    @rx.var(cache=True, initial_value=[])
    def get_current_page(self) -> list[PersonaUsuarioEstudiante]:
        start_index = self.offset
        end_index = start_index + self.limit
        return self.filtered_sorted_usuarios[start_index:end_index]

    def prev_page(self):
        if self.page_number > 1:
            self.offset -= self.limit

    def next_page(self):
        if self.page_number < self.total_pages:
            self.offset += self.limit

    def first_page(self):
        self.offset = 0

    def last_page(self):
        self.offset = (self.total_pages - 1) * self.limit

    def load_entries(self):
        # df = pd.read_csv(nba_csv)
        # df = df.replace("", np.nan)  # Replace empty strings with NaN
        # self.usuarios = [Usuario(**row) for _, row in df.iterrows()]
        # self.total_items = len(self.usuarios)
        """Get all Archivo from the database."""
        with Session(engine) as sesion:
            query = select(Persona,Usuario,Estudiante,UsuarioTieneRol,Rol).where(and_(Usuario.id==Estudiante.usuario_id
                                                                  ,Usuario.persona_id==Persona.id)
                                                                  ,Usuario.id==UsuarioTieneRol.usuario_id
                                                                  ,Rol.id==UsuarioTieneRol.rol_id)
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"

                query = query.where(
                        or_(
                            #Archivo.grupo_paquete.ilike(search_value),
                            Usuario.correo.ilike(search_value),
                            #Usuario.extension.ilike(search_value),
                            #Archivo.ruta.ilike(search_value),
                                                       
                        )
                    )

            if self.sort_value:
                sort_column = getattr(Usuario, self.sort_value)
                # if self.sort_value == "tamano_bytes":
                #     order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                # else:
                order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)

            #self.estudiantes = sesion.exec(query).all()
            self.estudiantes.clear()
            todos_los_estudiante = sesion.exec(query).all()
            self.total_items = len(todos_los_estudiante)
            for PP,UU,EE,URT,RR in todos_los_estudiante:
                persona_obj=PersonaUsuarioEstudiante(
                    id_persona=PP.id,
                    ci_persona=PP.ci,
                    nombres_persona=PP.nombre,
                    correo_usuario=UU.correo,
                    contrasena_usuario=UU.contrasena
                )
                self.estudiantes.append(persona_obj)


    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries()

    # @rx.var(cache=True)
    # def get_age_salary_chart_data(self) -> list[dict]:
    #     age_salary_data = {}
    #     age_count = {}

    #     for player in self.usuarios:
    #         if (
    #             not pd.isna(player.age)
    #             and not pd.isna(player.salary)
    #             and player.team in self.selected_items["teams"]
    #             and player.college in self.selected_items["colleges"]
    #             and player.position in self.selected_items["positions"]
    #             and self.age[0] <= player.age <= self.age[1]
    #             and self.salary[0] <= float(player.salary) <= self.salary[1]
    #         ):
    #             age = player.age
    #             if age not in age_salary_data:
    #                 age_salary_data[age] = 0
    #                 age_count[age] = 0

    #             age_salary_data[age] += float(player.salary)
    #             age_count[age] += 1

    #     return [
    #         {
    #             "age": age,
    #             "average salary": round(
    #                 age_salary_data.get(age, 0) / age_count.get(age, 1), 2
    #             ),
    #         }
    #         for age in range(self.age[0], self.age[1] + 1)  # Ensure we include all ages
    #     ]

    # @rx.var(cache=True)
    # def get_position_salary_chart_data(self) -> list[dict]:
    #     position_salary_data = {}
    #     position_count = {}

    #     for player in self.usuarios:
    #         if (
    #             not pd.isna(player.position)
    #             and not pd.isna(player.salary)
    #             and player.team in self.selected_items["teams"]
    #             and player.college in self.selected_items["colleges"]
    #             and player.position in self.selected_items["positions"]
    #             and self.age[0] <= player.age <= self.age[1]
    #             and self.salary[0] <= float(player.salary) <= self.salary[1]
    #         ):
    #             position = player.position
    #             if position not in position_salary_data:
    #                 position_salary_data[position] = 0
    #                 position_count[position] = 0

    #             position_salary_data[position] += float(player.salary)
    #             position_count[position] += 1

    #     return [
    #         {
    #             "position": position,
    #             "average salary": round(
    #                 position_salary_data[position] / position_count[position], 2
    #             ),
    #         }
    #         for position in position_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_team_salary_chart_data(self) -> list[dict]:
    #     team_salary_data = {}
    #     team_count = {}

    #     for player in self.usuarios:
    #         if (
    #             not pd.isna(player.team)
    #             and not pd.isna(player.salary)
    #             and player.team in self.selected_items["teams"]
    #             and player.college in self.selected_items["colleges"]
    #             and player.position in self.selected_items["positions"]
    #             and self.age[0] <= player.age <= self.age[1]
    #             and self.salary[0] <= float(player.salary) <= self.salary[1]
    #         ):
    #             team = player.team
    #             if team not in team_salary_data:
    #                 team_salary_data[team] = 0
    #                 team_count[team] = 0

    #             team_salary_data[team] += float(player.salary)
    #             team_count[team] += 1

    #     return [
    #         {
    #             "team": team,
    #             "average salary": round(team_salary_data[team] / team_count[team], 2),
    #         }
    #         for team in team_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_college_salary_chart_data(self) -> list[dict]:
    #     college_salary_data = {}
    #     college_count = {}

    #     for player in self.usuarios:
    #         if (
    #             not pd.isna(player.college)
    #             and not pd.isna(player.salary)
    #             and player.team in self.selected_items["teams"]
    #             and player.college in self.selected_items["colleges"]
    #             and player.position in self.selected_items["positions"]
    #             and self.age[0] <= player.age <= self.age[1]
    #             and self.salary[0] <= float(player.salary) <= self.salary[1]
    #         ):
    #             college = player.college
    #             if college not in college_salary_data:
    #                 college_salary_data[college] = 0
    #                 college_count[college] = 0

    #             college_salary_data[college] += float(player.salary)
    #             college_count[college] += 1

    #     return [
    #         {
    #             "college": college,
    #             "average salary": round(
    #                 college_salary_data[college] / college_count[college], 2
    #             ),
    #         }
    #         for college in college_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_team_age_average_data(self) -> list[dict]:
    #     team_age_data = {}
    #     team_count = {}

    #     for player in self.usuarios:
    #         if (
    #             not pd.isna(player.team)
    #             and not pd.isna(player.age)
    #             and player.team in self.selected_items["teams"]
    #             and player.college in self.selected_items["colleges"]
    #             and player.position in self.selected_items["positions"]
    #             and self.age[0] <= player.age <= self.age[1]
    #             and self.salary[0] <= float(player.salary) <= self.salary[1]
    #         ):
    #             team = player.team
    #             if team not in team_age_data:
    #                 team_age_data[team] = []
    #                 team_count[team] = 0

    #             team_age_data[team].append(player.age)
    #             team_count[team] += 1

    #     return [
    #         {
    #             "team": team,
    #             "average age": round(sum(ages) / team_count[team], 2),
    #         }
    #         for team, ages in team_age_data.items()
    #     ]

    # @rx.var(cache=True)
    # def get_position_age_average_data(self) -> list[dict]:
    #     position_age_data = {}
    #     position_count = {}

    #     for player in self.usuarios:
    #         if (
    #             not pd.isna(player.position)
    #             and not pd.isna(player.age)
    #             and player.team in self.selected_items["teams"]
    #             and player.college in self.selected_items["colleges"]
    #             and player.position in self.selected_items["positions"]
    #             and self.age[0] <= player.age <= self.age[1]
    #             and self.salary[0] <= float(player.salary) <= self.salary[1]
    #         ):
    #             position = player.position
    #             if position not in position_age_data:
    #                 position_age_data[position] = []
    #                 position_count[position] = 0

    #             position_age_data[position].append(player.age)
    #             position_count[position] += 1

    #     return [
    #         {
    #             "position": position,
    #             "average age": round(sum(ages) / position_count[position], 2),
    #         }
    #         for position, ages in position_age_data.items()
    #     ]

    # def add_selected(self, list_name: str, item: str):
    #     self.selected_items[list_name].append(item)

    # def remove_selected(self, list_name: str, item: str):
    #     self.selected_items[list_name].remove(item)

    # def add_all_selected(self, list_name: str):
    #     self.selected_items[list_name] = list(all_items[list_name])

    # def clear_selected(self, list_name: str):
    #     self.selected_items[list_name].clear()

    # def random_selected(self, list_name: str):
    #     self.selected_items[list_name] = np.random.choice(
    #         all_items[list_name],
    #         size=np.random.randint(1, len(all_items[list_name]) + 1),
    #         replace=False,
    #     ).tolist()
