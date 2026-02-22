import reflex as rx
#from .player import Player
from ..model.p_u_estudiante_model import EstudianteUsuarioPersona

from ..model.usuario_model import Usuario
from ..model.person_model import Persona
from ..model.estudiante_model import Estudiante
from ..model.inscripcion_model import Inscripcion
from ..model.curso_model import Curso

#from ..model.p_u_model import EstudianteUsuarioPersona
from ..model.registrar_p_a_model import Registro

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc, and_

from datetime import date
from datetime import datetime

#from .data_items import all_items
#import pandas as pd
import numpy as np
from typing import List, Dict

#nba_csv = "nbastats.csv"


class TableUsuarioEstudianteState(rx.State):
    """The app state."""

    players: list[EstudianteUsuarioPersona] = []

    nro_estudiantes:int=0
    nro_docentes:int=0
    nro_administradores:int=0

    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    total_items: int = 0
    offset: int = 0
    limit: int = 10  # Number of rows per page

    #selected_items: Dict[str, List] = (
    #    all_items  # We add all items to the selected items by default
    #)
    age: tuple[int, int] = (19, 40)
    salary: tuple[int, int] = (0, 25000000)

    estado_tipo_u:str=""
    

    @rx.event(background=True)
    async def delete_user_by_id_persona(self,id_p,id_log:str):
        async with self:
            delete_user(id_p)
            self.load_entries_usuarios_ee(self.estado_tipo_u)


            #self.items.clear()
            #if self.tipo_user=="Tutor":
            #    person_=delete_person_service(id_p)########## hay que hacer algunos ajustes
            #    for P in person_:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
                        #PersoUsua=EstudianteUsuarioPersona(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
            #            PersoUsua=EstudianteUsuarioPersona(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=self.tipo_user,celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password")
            #            self.items.append(PersoUsua)
            #else:
            #person_usuarios_ss=delete_user_id_p(id_p)########## hay que hacer algunos ajustes
            #rx.redirect("/g_usuarios")    
            
            #update_users_estado(id_p=id_p,id_log=int(id_log))

            #self.load_entries(self.tipo_user)
            #for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
            #            PersoUsua=EstudianteUsuarioPersona(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
             #           print("---------------                  ",PersoUsua.tipo_u)
              #          self.items.append(PersoUsua)
            #TableStateUsers.load_entries(TableStateUsers.tipo_user)
            #self.users.clear()
            
            #self.load_entries
            #return rx.redirect("/g_usuarios")   ######probando
        

    @rx.event(background=True)
    async def delete_user_by_id_persona_actualiza(self,id_p,id_log:str):
        async with self:
            #self.items.clear()
            #if self.tipo_user=="Tutor":
            #person_=delete_person_service(id_p)########## hay que hacer algunos ajustes
            #    for P in person_:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
                        #PersoUsua=EstudianteUsuarioPersona(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
            #            PersoUsua=EstudianteUsuarioPersona(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=self.tipo_user,celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password")
            #            self.items.append(PersoUsua)
            #else:
            #person_usuarios_ss=delete_user_id_p(id_p)########## hay que hacer algunos ajustes
            #rx.redirect("/g_usuarios")    
            update_users_estado(id_p=id_p,id_log=int(id_log))

            #self.load_entries(self.tipo_user)
            #for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
            #            PersoUsua=EstudianteUsuarioPersona(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
             #           print("---------------                  ",PersoUsua.tipo_u)
              #          self.items.append(PersoUsua)
            #TableStateUsers.load_entries(TableStateUsers.tipo_user)
            #self.users.clear()
            
            #self.load_entries
            #return rx.redirect("/g_usuarios")   ######probando




    @rx.var(cache=True)
    def filtered_sorted_players(self) -> list[EstudianteUsuarioPersona]:
        players = self.players

        # Filter players based on selected item
        if self.sort_value:
            if self.sort_value in ["nombreee"]:
                players = sorted(
                    players,
                    key=lambda player: float(getattr(player, self.sort_value)),
                    reverse=self.sort_reverse,
                )
            else:
                players = sorted(
                    players,
                    key=lambda player: str(getattr(player, self.sort_value)).lower(),
                    reverse=self.sort_reverse,
                )

        # Filter players based on search value
        if self.search_value:
            search_value = self.search_value.lower()
            players = [
                player
                for player in players
                if any(
                    search_value in str(getattr(player, attr)).lower()
                    for attr in [
                         "nombre",
                        "paterno",
                        "materno",
                        "ci",
                        "username", "email", "celular"
                    ]
                )
            ]

        return players

    @rx.var(cache=True)
    def page_number(self) -> int:
        return (self.offset // self.limit) + 1

    @rx.var(cache=True)
    def total_pages(self) -> int:
        return (self.total_items // self.limit) + (
            1 if self.total_items % self.limit else 0
        )

    @rx.var(cache=True, initial_value=[])
    def get_current_page(self) -> list[EstudianteUsuarioPersona]:
        start_index = self.offset
        end_index = start_index + self.limit
        return self.filtered_sorted_players[start_index:end_index]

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

    def load_entries_33333(self):
        #df = pd.read_csv(nba_csv)
        df = df.replace("", np.nan)  # Replace empty strings with NaN
        self.players = [EstudianteUsuarioPersona(**row) for _, row in df.iterrows()]
        self.total_items = len(self.players)

    # def cargar_estudiantes_a_la_lista(self) -> list[EstudianteUsuarioPersona]:
             
    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("ccargar de la base ede datos  solo estudiantes")
    #         query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
            
    #         person_usuarios_ss = session.exec(query).all()
    #         self.lista_estudiantes.clear()
    #         #self.users.clear()
    #         #if tipo_usuario!="Tutor":
    #         for P, U in person_usuarios_ss:
    #                 #self.users.append(P)
    #                 #print("............................................................")
    #                 PersoUsua=EstudianteUsuarioPersona(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
    #                 #print(PersoUsua)
    #                 self.lista_estudiantes.append(PersoUsua)
            
    #         #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

    def cantidad_por_tipo_usuario(self):

        engine=connect()
        with Session(engine) as session:
        
            print("ccargar de la base ede datos  solo estudiantes")
            query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
            person_usuarios_ss = session.exec(query).all()
            self.nro_estudiantes=len(person_usuarios_ss)

            query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Docente")
            person_usuarios_ss = session.exec(query).all()
            self.nro_docentes=len(person_usuarios_ss)
            
            query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Administrador")
            person_usuarios_ss = session.exec(query).all()
            self.nro_administradores=len(person_usuarios_ss)
            
            #print("::::::::::::::::        

    def load_entries_usuarios_estudiantes(self) -> list[EstudianteUsuarioPersona]:
        self.cantidad_por_tipo_usuario()
        """Get all users from the database."""
        #self.estado_tipo_u=tipo_usu
        #print("--------------------------------               TabsState.tab_selected        ",f"{TabsState.getValue} ")
        #print("--------------------------------             #################  self.tipo_user       ",self.tipo_user)
      
        engine=connect()
        with Session(engine) as session:
        
            print("ccargar de la bas ede datos   load_entries_usuarios_estudiantes")
            # query = select(Persona,Usuario,Estudiante,Inscripcion).where(and_(Usuario.id==Estudiante.usuario_id
            #                                                                   ,Usuario.persona_id==Persona.id
            #                                                                   ,Usuario.tipo_u=="Estudiante"
            #                                                                   ,Inscripcion.estudiante_id==Estudiante.id
            #                                                                   ))
            query = select(Persona,Usuario,Estudiante).where(and_(Usuario.id==Estudiante.usuario_id
                                                                              ,Usuario.persona_id==Persona.id
                                                                              ,Usuario.tipo_u=="Estudiante"
                                                                              
                                                                              ))
            if self.search_value != "":
                search_value = (
                    f"%{self.search_value.lower()}%"
                )
                #if tipo_usuario!="Tutor":
                query = query.where(
                        or_(
                            Persona.nombre.ilike(search_value),
                            Persona.paterno.ilike(search_value),
                            Persona.materno.ilike(search_value),
                            Persona.ci.ilike(
                                search_value
                            ),
                            
                            Usuario.username.ilike(search_value),
                            Usuario.email.ilike(search_value),
                            Usuario.celular.ilike(search_value),
                        )
                    )
                

            if self.sort_value != "" and self.sort_value in ["nombre", "paterno", "materno", "ci"]:
                sort_column = getattr(
                    Persona, self.sort_value,
                    
                )
                order = asc(sort_column)
                query = query.order_by(order)

            

            if self.sort_reverse :                
                order = desc("nombre")
                query = query.order_by(order)
            elif ~self.sort_reverse :  
                order = asc("nombre")
                query = query.order_by(order)

            

            person_usuarios_ss = session.exec(query).all()
            print("\n\n\n\n")
            print("Cantidad de estudiantes: ", len(person_usuarios_ss))
            print("\n\n\n\n")

            self.players.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            for P, U ,ee in person_usuarios_ss:
                    #self.users.append(P)
                    #print("............................................................")
                    PersoUsua=EstudianteUsuarioPersona(
                        id=ee.id
                        ,nro_registro=ee.nro_registro
                        ,ci=P.ci
                                                       ,nombre=P.nombre
                                                       ,paterno=P.paterno
                                                       ,materno=P.materno
                                                       ,sexo=P.sexo
                                                       ,fecha_n=P.fecha_n
                                                       ,id_persona=P.id
                                                       ,tipo_u=U.tipo_u
                                                       ,celular=U.celular
                                                       ,direccion=U.direccion
                                                       ,email=U.email
                                                       ,username=U.username
                                                       ,password=U.password
                                                       ,persona_id=U.persona_id)
                    #print(PersoUsua)
                    self.players.append(PersoUsua)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            self.total_items = len(self.players)
            ###########################################
            



    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries_usuarios_estudiantes()


    def add_selected(self, list_name: str, item: str):
        self.selected_items[list_name].append(item)

    def remove_selected(self, list_name: str, item: str):
        self.selected_items[list_name].remove(item)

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


###############

#############################  conexion a base de datos
def update_users_estado(id_p:int,id_log:int):
    engine=connect()
    with Session(engine) as session:
            query=select(Usuario).where(Usuario.persona_id==id_p) 
            results = session.exec(query)  
            user = results.one()  
            print("uuuuuu  vuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu:", user)  
            user.estado=False
            session.add(user)  

            statement = select(Registro).where(Registro.usuario_id==user.id)  
            results = session.exec(statement)  
            registro_1 = results.one()  
                #print("persona 1:", person) 
            registro_1.estado=False
            session.add(registro_1) 

            fecha_actual = datetime.now() 
            print("                          se ha eliminado un usuario: ",fecha_actual)
            print(f"      elimino el administrador con el id :{id_log} Admin")
            #reg=Registro(administrador_id=id_log,usuario_id=user.id,fecha_r=str(fecha_actual))
                    #create_un_registro(reg)
            #session.add(reg)

            session.commit()  
            session.refresh(user)  
########  eliminar persona
def delete_person(id_p:int):
    engine=connect()
    with Session(engine) as session:
        query=select(Persona).where(Persona.id==id_p)
        person_delete=session.exec(query).one()
        session.delete(person_delete)
        session.commit()
        query=select(Persona)
        return session.exec(query).all()
    
def delete_user(id_p:int):
    engine=connect()
    with Session(engine) as session:
            query=select(Persona).where(Persona.id==id_p)
            user = session.exec(query).first()
            session.delete(user)
            session.commit()