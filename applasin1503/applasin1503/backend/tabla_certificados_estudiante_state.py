import reflex as rx
#from .player import Player
#from ..model.p_u_model import PersonaUsuario

from ..model.usuario_model import Usuario
from ..model.person_model import Persona
from ..model.estudiante_model import Estudiante
from ..model.instructor_model import Instructor


from ..model.paquete_model import Paquete
from ..model.laboratorio_model import Laboratorio
from ..model.costo_model import Costo



from ..model.certificado_model  import Certificado
from ..model.historial_model import Historial
from ..model.curso_model import Curso
#from ..model.p_u_model import PersonaUsuario
from ..model.registrar_p_a_model import Registro

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc,and_

from datetime import date
from datetime import datetime

from .data_items import all_items
# import pandas as pd
import numpy as np
from typing import List, Dict

from ..model.detalle_certificado_estudiante_model import CertificadoEstudianteHistorial
from ..model.detalle_certificado_curso_model import CertificadoCursoHistorial

#nba_csv = "nbastats.csv"


class TableCertificadosEstudianteState(rx.State):
    """The app state."""

    players: list[CertificadoEstudianteHistorial] = []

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

    tabla_id_estudiante:int=0

    @rx.var(cache=True)
    def filtered_sorted_players(self) -> list[CertificadoEstudianteHistorial]:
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
                         "nota", "fecha_cierre"
                        #"username", "email", "celular"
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
    def get_current_page(self) -> list[CertificadoEstudianteHistorial]:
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

    # def load_entries_33333(self):
    #     #df = pd.read_csv(nba_csv)
    #     df = df.replace("", np.nan)  # Replace empty strings with NaN
    #     self.players = [PersonaUsuario(**row) for _, row in df.iterrows()]
    #     self.total_items = len(self.players)

    # def cargar_estudiantes_a_la_lista(self) -> list[DetalleEstudianteInscrito]:
             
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
    #                 PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
    #                 #print(PersoUsua)
    #                 self.lista_estudiantes.append(PersoUsua)
            
    #         #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            

    def load_entries_detalle_certificado_de_estudiantes(self,id_Estudiante:int) -> list[CertificadoEstudianteHistorial]:
        self.tabla_id_estudiante=id_Estudiante
        id_estt=int(id_Estudiante)
        """Get all users from the database."""
        
        #print("--------------------------------               TabsState.tab_selected        ",f"{TabsState.getValue} ")
        #print("--------------------------------             #################  self.tipo_user       ",self.tipo_user)
      
        engine=connect()
        with Session(engine) as session:
        
            print("ccargar de la bas ede datos  si el tipo de usuario es vacio")

            #########
            query = select(Persona,Usuario,Estudiante,Historial,Certificado,Curso,Instructor,Paquete,Laboratorio,Costo).where(and_(Usuario.tipo_u=="Estudiante"
                                                                                         ,Estudiante.usuario_id==Usuario.id
                                                                                         ,Persona.id==Usuario.persona_id
                                                                                         ,Estudiante.id==Historial.estudiante_id
                                                                                         ,Historial.id==Certificado.historial_id
                                                                                         ,Curso.id==Historial.curso_id
                                                                                         ,Curso.estado=="Finalizado"
                                                                                         #,Curso.estado=="Finalizado"
                                                                                         ,Estudiante.id==id_estt
                                                                                         ,Curso.instructor_id==Instructor.id
                                                                                         ,Curso.paquete_id==Paquete.id
                                                                                         ,Curso.laboratorio_id==Laboratorio.id
                                                                                         ,Curso.costo_id==Costo.id
                                                                                         ))
            if self.search_value != "":
                search_value = (
                    f"%{self.search_value.lower()}%"
                )
                #if tipo_usuario!="Tutor":
                query = query.where(
                        or_(
                            Historial.fecha_cierre.ilike(search_value),
                            Historial.nota.ilike(search_value),
                            
                            
                            # Usuario.username.ilike(search_value),
                            # Usuario.email.ilike(search_value),
                            # Usuario.celular.ilike(search_value),
                        )
                    )
                

            if self.sort_value != "" and self.sort_value in ["nota", "fecha_cierre"]:
                sort_column = getattr(
                    Historial, self.sort_value,
                    #Persona, self.sort_value,
                )
                order = asc(sort_column)
                query = query.order_by(order)

            

            if self.sort_reverse :                
                order = desc("nota")
                query = query.order_by(order)
            elif ~self.sort_reverse :  
                order = asc("fecha_cierre")
                query = query.order_by(order)

            

            person_usuarios_ss = session.exec(query).all()
            self.players.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            #Persona,Usuario,Estudiante,Historial,Certificado,Curso,Instructor,Paquete,Laboratorio,Costo
            for P, U,ee ,hh ,cert , cc,ii,pp,ll,cost in person_usuarios_ss:

                    cert_estudiante_historial=CertificadoEstudianteHistorial(
                                                                                id=cert.id
                                                                                ,codigo_certificado=cert.codigo_certificado
                                                                                ,historial_id=hh.id
                                                                                ,fecha_evaluacion=hh.fecha_evaluacion
                                                                                ,fecha_cierre=hh.fecha_cierre
                                                                                ,nota=hh.nota    
                                                                                                      ,password=U.password
                                                                                                      ,username=U.username
                                                                                                      ,email=U.email
                                                                                                    ,direccion=U.direccion
                                                                                                    ,celular=U.celular

                                                                                                    ,persona_id=P.id

                                                                                                    ,tipo_u=U.tipo_u

                                                                                                      ,ci=P.ci
                                                                                                      ,nombre=P.nombre
                                                                                                      ,paterno=P.paterno
                                                                                                      ,materno=P.materno
                                                                                                      ,sexo=P.sexo
                                                                                                      ,fecha_n=P.fecha_n
                                                                                                        
                                                                                                    ,estudiante_id=ee.id

                                                                                                    ,nro_registro=ee.nro_registro
                                                                                                    ,usuario_id=ee.usuario_id
                                                                                                    
                                                                                                    ,curso_id=cc.id
                                                                                                    ###################
                                                                                                    ,paralelo=cc.paralelo

                                               ,fecha_inicio=cc.fecha_inicio
                                               ,duracion=cc.duracion

                                               ,modalidad=cc.modalidad
                                               ,descripcion=cc.descripcion
                                               
                                               ,horario=cc.horario
                                               ,estado=cc.estado
                                               
                                               ,instructor_id=cc.instructor_id
                                               
                                               ,paquete_id=cc.paquete_id
                                               ,titulo=pp.titulo
                                               ,nivel=pp.nivel
                                               ,nombre_archivo=pp.nombre_archivo
                                               ,descripcion_p=pp.descripcion
                                               ,nombre_logo=pp.nombre_logo


                                               ,laboratorio_id=cc.laboratorio_id
                                               ,nombre_lab=ll.nombre
                                               ,cupo=ll.cupo
                                               ,ubicacion_gps=ll.ubicacion_gps
                                               #,direccion=ll.direccion

                                               ,costo_id=cc.costo_id
                                               ,monto=cost.monto
                                               ,moneda=cost.moneda
                                               ,descripcion_costo=cost.descripcion
                                                                                                    
                                                                                                    )
                    self.players.append(cert_estudiante_historial)

                                                                                                    
                
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            self.total_items = len(self.players)
            ###########################################
            



    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries_detalle_certificado_de_estudiantes(self.tabla_id_estudiante)


    def add_selected(self, list_name: str, item: str):
        self.selected_items[list_name].append(item)

    def remove_selected(self, list_name: str, item: str):
        self.selected_items[list_name].remove(item)

    def add_all_selected(self, list_name: str):
        self.selected_items[list_name] = list(all_items[list_name])

    def clear_selected(self, list_name: str):
        self.selected_items[list_name].clear()

    def random_selected(self, list_name: str):
        self.selected_items[list_name] = np.random.choice(
            all_items[list_name],
            size=np.random.randint(1, len(all_items[list_name]) + 1),
            replace=False,
        ).tolist()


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