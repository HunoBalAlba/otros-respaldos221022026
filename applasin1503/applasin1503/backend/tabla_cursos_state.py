import reflex as rx
#from .player import Player
#from ..model.p_u_model import Curso

from ..model.usuario_model import Usuario
from ..model.person_model import Persona
from ..model.p_u_model import PersonaUsuario
from ..model.detalle_curso_model import DetalleCurso
from ..model.curso_model import Curso
from ..model.registrar_p_a_model import Registro
from ..model.inscripcion_model import Inscripcion

from ..model.estudiante_model import Estudiante

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc, and_

from datetime import date
from datetime import datetime

#from .data_items import all_items
#import pandas as pd
import numpy as np
from typing import List, Dict

#nba_csv = "nbastats.csv"

from ..model.instructor_model import Instructor
from ..model.paquete_model import Paquete
from ..model.horario_model import Horario
from ..model.laboratorio_model import Laboratorio
from ..model.costo_model import Costo


class TableCursosState(rx.State):

    """The app state."""

    estado_curso:str=""
    nro_cursos_vigentes:int=0
    nro_cursos_cerrados:int=0

    #players: list[Curso] = []
    players: list[DetalleCurso] = []
    
    lista_estudiantes_inscritos: list[DetalleCurso] = []
    lista_estudiantes_inscritos_a_curso:Dict[str, List]={}
    dic_cursos={}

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

    

    @rx.event(background=True)
    async def delete_user_by_id_persona(self,id_p,id_log:str):
        async with self:
            delete_user(id_p)
            self.load_entries()
            #self.items.clear()
            #if self.tipo_user=="Tutor":
            #    person_=delete_person_service(id_p)########## hay que hacer algunos ajustes
            #    for P in person_:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
                        #PersoUsua=Curso(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
            #            PersoUsua=Curso(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=self.tipo_user,celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password")
            #            self.items.append(PersoUsua)
            #else:
            #person_usuarios_ss=delete_user_id_p(id_p)########## hay que hacer algunos ajustes
            #rx.redirect("/g_usuarios")    
            
            #update_users_estado(id_p=id_p,id_log=int(id_log))

            #self.load_entries(self.tipo_user)
            #for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
            #            PersoUsua=Curso(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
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
                        #PersoUsua=Curso(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
            #            PersoUsua=Curso(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=self.tipo_user,celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password")
            #            self.items.append(PersoUsua)
            #else:
            #person_usuarios_ss=delete_user_id_p(id_p)########## hay que hacer algunos ajustes
            #rx.redirect("/g_usuarios")    
            update_users_estado(id_p=id_p,id_log=int(id_log))

            #self.load_entries(self.tipo_user)
            #for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
            #            PersoUsua=Curso(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
             #           print("---------------                  ",PersoUsua.tipo_u)
              #          self.items.append(PersoUsua)
            #TableStateUsers.load_entries(TableStateUsers.tipo_user)
            #self.users.clear()
            
            #self.load_entries
            #return rx.redirect("/g_usuarios")   ######probando




    @rx.var(cache=True)
    def filtered_sorted_players(self) -> list[DetalleCurso]:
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
                         "fecha_inicio", "modalidad", "estado","titulo","nivel"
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
    def get_current_page(self) -> list[DetalleCurso]:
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
    
    def reset_de_atributos():
        print("reset atributos de tabla curso state")

    def load_entries_33333(self):
        #df = pd.read_csv(nba_csv)
        df = df.replace("", np.nan)  # Replace empty strings with NaN
        self.players = [DetalleCurso(**row) for _, row in df.iterrows()]
        self.total_items = len(self.players)

    def cargar_estudiantes_a_la_lista_333333333333(self) -> list[DetalleCurso]:
             
        engine=connect()
        with Session(engine) as session:
        
            print("ccargar de la base ede datos  solo estudiantes")
            query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
            
            person_usuarios_ss = session.exec(query).all()
            self.lista_estudiantes.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #print("............................................................")
                    PersoUsua=DetalleCurso(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    self.lista_estudiantes.append(PersoUsua)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

    # def cargar_estudiantes_a_la_lista_incritos_1111111(self,id_curso:int) -> list[str]:
             
    #     engine=connect()
    #     with Session(engine) as session:
        
    #         print("ccargar de la base ede datos  solo estudiantes")
    #         query = select(Persona,Usuario,Estudiante,Curso).join(Inscripcion).where(and_(Estudiante.id==Inscripcion.estudiante_id)
    #                                                                                  ,Estudiante.usuario_id==Usuario.id
    #                                                                                  ,Usuario.persona_id==Persona.id
    #                                                                                  ,Curso.id==id_curso)
            
    #         person_usuarios_ss = session.exec(query).all()
    #         self.lista_estudiantes_inscritos_a_curso.clear()

    #         for P, U,ee,cc in person_usuarios_ss:
    #                 #self.users.append(P)
    #                 #print("............................................................")
    #                 PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
    #                 #print(PersoUsua)
    #                 self.lista_estudiantes_inscritos_a_curso.append(f"{PersoUsua.nombre} {PersoUsua.paterno} {PersoUsua.materno}" )
    #         print("000000000000000000000000000000000000000")
    #         print(self.lista_estudiantes_inscritos_a_curso)
    #         print("::::::::::::::::                             eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee                 ::::::::::::::::::::::::::::::::::::::")
    #     return self.lista_estudiantes_inscritos_a_curso
    
 


    def cargar_estudiantes_a_la_lista_incrito_a_cad_curso(self,id_curso:int) -> list[PersonaUsuario]:
             
        engine=connect()
        with Session(engine) as session:
        
            #print("222222222222222222222222222222222222222222222222222222222222222222")
            query = select(Persona,Usuario,Estudiante,Inscripcion).where(and_(Estudiante.id==Inscripcion.estudiante_id)
                                                                                     ,Estudiante.usuario_id==Usuario.id
                                                                                     ,Usuario.persona_id==Persona.id
                                                                                     ,Inscripcion.curso_id==id_curso)
            
            person_usuarios_ss = session.exec(query).all()
            #self.lista_estudiantes_inscritos_a_curso.clear()
            lista_estudiantes:list[str]=[]
            cont :int=0
            for P, U,ee,ii in person_usuarios_ss:
                    cont=cont+1
                    #self.users.append(P)
                    #print("..................           cont:",cont)
                    PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    #lista_estudiantes.append(f"{PersoUsua.nombre} {PersoUsua.paterno}" )
                    lista_estudiantes.append(PersoUsua)
            #print("000000000000000000000000000000000000000")
            #print(lista_estudiantes)
            #print("::::::::::::::::                             eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee                 ::::::::::::::::::::::::::::::::::::::")
        return lista_estudiantes
    
    def contar_curso_vigentes_cerrados(self) -> list[PersonaUsuario]:
        # estado_curso:str=""
        # nro_cursos_vigentes:int=0
        # nro_cursos_cerrados:int=0
        engine=connect()
        with Session(engine) as session:
            query = select(Curso).where(Curso.estado=="En Curso")
            person_usuarios_ss = session.exec(query).all()
            self.nro_cursos_vigentes=len(person_usuarios_ss)
           
            query = select(Curso).where(Curso.estado=="Finalizado")
            person_usuarios_ss = session.exec(query).all()
            self.nro_cursos_cerrados=len(person_usuarios_ss)

        

    def load_entries_cursos_por_estado(self,estado:str) -> list[DetalleCurso]:
        self.contar_curso_vigentes_cerrados()
        self.estado_curso=estado
        """Get all users from the database."""
        
        #print("--------------------------------               TabsState.tab_selected        ",f"{TabsState.getValue} ")
        #print("--------------------------------             #################  self.tipo_user       ",self.tipo_user)
      
        engine=connect()
        with Session(engine) as session:
        
            print("cargar de la base de datos todos los cursos")
            #query = select(Curso)
            #query = select(Curso,Instructor).join(Curso).where(Curso.instructor_id==Instructor.id)
            
            query = select(Curso,Instructor,Paquete,Laboratorio,Costo,Usuario,Persona).where(and_(Curso.instructor_id==Instructor.id
                                                                                          ,Curso.paquete_id==Paquete.id
                                                                                          #,Curso.horario_id==Horario.id
                                                                                          ,Curso.laboratorio_id==Laboratorio.id
                                                                                          ,Curso.costo_id==Costo.id
                                                                                          ,Usuario.id==Instructor.usuario_id
                                                                                          ,Persona.id==Usuario.persona_id
                                                                                          ,Curso.estado==estado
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
                            
                            Curso.fecha_inicio.ilike(search_value),
                            Curso.estado.ilike(search_value),

                            Paquete.titulo.ilike(search_value),
                            
                        )
                    )
                

            if self.sort_value != "" and self.sort_value in ["fecha_inicio", "modalidad", "estado"]:
                sort_column = getattr(
                    Curso, self.sort_value,
                    
                )
                order = asc(sort_column)
                query = query.order_by(order)
            if self.sort_value != "" and self.sort_value in ["titulo","nivel"]:
                sort_column = getattr(
                    Paquete, self.sort_value,
                    
                )
                order = asc(sort_column)
                query = query.order_by(order)

            

            if self.sort_reverse :                
                order = desc("titulo")
                query = query.order_by(order)
            elif ~self.sort_reverse :  
                order = asc("titulo")
                query = query.order_by(order)

            

            person_usuarios_ss = session.exec(query).all()
            self.players.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            #query = select(Curso,Instructor,Paquete,Horario,Laboratorio,Costo).join(Curso) 
            # query = select(Curso,Instructor,Paquete,Horario,Laboratorio,Costo,Usuario,Persona
            cont_:int=100
            for cc,ii,pp,ll,cost,uu,person in person_usuarios_ss:
                    cont_=cont_+1
                    print("----------------------------",pp.titulo,"       cont cargar cursos: ",cont_)
            #for cc in person_usuarios_ss:
                    #self.users.append(P)
                    #print("................................... tabla cursos .........................")
                    # print(cc)
                    # print(ii)
                    # print(pp)
                    # print(hh)
                    # print(ll)
                    # print(cost)
                    # print(uu)
                    # print(person)
                    print("............................................................")
                    
                    detalle_curso=DetalleCurso(id=cc.id
                                               ,paralelo=cc.paralelo

                                               ,fecha_inicio=cc.fecha_inicio
                                               ,duracion=cc.duracion

                                               ,modalidad=cc.modalidad
                                               ,descripcion=cc.descripcion
                                               
                                               ,horario=cc.horario
                                               ,estado=cc.estado
                                               
                                               ,instructor_id=cc.instructor_id
                                               ,enlace_cv=ii.enlace_cv
                                               ,nro_contrato=ii.nro_contrato
                                               ,usuario_id=ii.usuario_id

                                               ,nombre_i=person.nombre
                                               ,paterno=person.paterno
                                               ,materno=person.materno

                                               ,paquete_id=cc.paquete_id
                                               ,titulo=pp.titulo
                                               ,nivel=pp.nivel
                                               ,nombre_archivo=pp.nombre_archivo
                                               ,descripcion_p=pp.descripcion
                                               ,nombre_logo=pp.nombre_logo

                                            #    ,horario_id=cc.horario_id
                                            #    ,hora_inicio=hh.hora_inicio
                                            #    ,hora_final=hh.hora_final
                                            #    ,dias=hh.dias

                                               ,laboratorio_id=cc.laboratorio_id
                                               ,nombre=ll.nombre
                                               ,cupo=ll.cupo
                                               ,ubicacion_gps=ll.ubicacion_gps
                                               ,direccion=ll.direccion

                                               ,costo_id=cc.costo_id
                                               ,monto=cost.monto
                                               ,moneda=cost.moneda
                                               ,descripcion_costo=cost.descripcion
                                               )
                    lista_ee_query=self.cargar_estudiantes_a_la_lista_incrito_a_cad_curso(id_curso=cc.id)
                    print("...........   ")
                    print("id_curso ",cc.id)
                    print(lista_ee_query)
                    print("...........")
                    #lista_ee:List[PersonaUsuario]=[]
                    #dic_estudiante_en_curso:Dict[int,List]={cc.id,lista_ee_query}
                    #for ee in lista_ee_query:
                    if len (lista_ee_query)!=0:
                        #print("                \n\n lista_ee_query")
                        #print(lista_ee_query)
                        #print("\n\n ")
                        self.lista_estudiantes_inscritos_a_curso.update({cc.id:lista_ee_query})
                    #print(PersoUsua)
                    self.players.append(detalle_curso)
            print("::::::::::::::::                      mostrar los cursos  ")
            print(" numero  de cursos: ",len(self.players))
            for aa in self.players:
                print(f"::::::::::::::::                      mostrar los estudiantes en cada curso            {aa.titulo}            ::::::::::::::::::::::::::::::::::::::")
                print(self.lista_estudiantes_inscritos_a_curso.get(aa.id))
                print("::::::::::::::::                     --------------------------------------                        ::::::::::::::::::::::::::::::::::::::")
            
            #print(self.lista_estudiantes_inscritos_a_curso)
            #print(len(self.lista_estudiantes_inscritos_a_curso))
            
            self.total_items = len(self.players)
            ###########################################
            



    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries_cursos_por_estado(self.estado_curso)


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
        
    # @rx.event(background=True)
    # async def crear_nueva_inscripcion_555(self,data:dict):

    #     async with self:
    #         try:
                
    #             fecha_actual = datetime.now()
    #             print("fecha accct:::::     ",fecha_actual)
    #             print(" fecha cad      :.   ",str(fecha_actual))

    #             #for cc in self.lista_cursos_abiertos_detalle:
    #             #    print(f"id del curso   {cc.id}")
                
    #             for seleccionado_cc in self.selected_items["positions"]:
    #                  print("curso :  ",seleccionado_cc)
    #             #token_pago:str=""
    #             for cc in self.lista_cursos_abiertos_detalle:
    #                 #print(f"id del curso   {cc.id}")
    #                 if cc.titulo in self.selected_items["positions"]:
    #                     print(" id :  ",cc.id)
    #                     token_pago=str(datetime.now())
    #                     print("hola1")
    #                     pago_1=Pago(saldo=cc.monto,token=token_pago,pago_total=cc.monto)
    #                     print("hola 2")
    #                     self.crear_pago(pago_1)
    #                     print("hla 3")
    #                     time.sleep(1)
    #                     id_pago=self.obtener_id_pago(token_pago)
    #                     time.sleep(1)
    #                     inscr_=Inscripcion(pago_id=id_pago,fecha=str(datetime.now()),estudiante_id=self.estudiante_id,curso_id=cc.id)
    #                     self.crear_inscripcion(inscr_)


                
    #             print("Nombre del Estudiante: ",self.nombre_completo)
    #             print("id del Estudiante: ",self.estudiante_id)

    #             #crear id de pago
    #             #crear un token de pago
    #             #token_pago=str(datetime.now())
    #             #pago_1=Pago(saldo=)
    #             #creamos una inscripcion


                
    #             return rx.redirect("/")
                
                
    #         except BaseException as be:
    #                 self.error_save_user=True
    #                 print(" errrrrrrrrrr   crear_nueva_inscripcion    ",be.args)
    #                 self.error=be.args
    #         #finally:
    #             #TableStateUsers.load_entries(TableStateUsers.tipo_user)
    #     await self.handlenotify()     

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