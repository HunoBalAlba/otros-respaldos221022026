# import reflex as rx
# #from .player import Player
# #from ..model.p_u_model import PersonaUsuario

# from ..model.usuario_model import Usuario
# from ..model.person_model import Persona
# from ..model.estudiante_model import Estudiante
# from ..model.inscripcion_model import Inscripcion

# from ..model.certificado_model import Certificado
# from ..model.registrar_p_a_model import Registro

# from ..model.historial_model import Historial
# from ..model.curso_model import Curso
# from ..model.pago_model import Pago
# #from ..model.p_u_model import PersonaUsuario
# #from ..model.registrar_p_a_model import Registro
# from ..model.detalle_estudiante_inscrito_model import DetalleEstudianteInscrito

# from .connect_db import connect
# from sqlmodel import Session, select,col, asc, or_,desc,and_

# from datetime import date
# from datetime import datetime

# #from .data_items import all_items
# import pandas as pd
# import numpy as np
# from typing import List, Dict

# #nba_csv = "nbastats.csv"


# class TableTodoEstudianteInscritoState(rx.State):
#     """The app state."""

#     players: list[DetalleEstudianteInscrito] = []

#     search_value: str = ""
#     sort_value: str = ""
#     sort_reverse: bool = False

#     total_items: int = 0
#     offset: int = 0
#     limit: int = 10  # Number of rows per page

#     #selected_items: Dict[str, List] = (
#     #    all_items  # We add all items to the selected items by default
#     #)
#     age: tuple[int, int] = (19, 40)
#     salary: tuple[int, int] = (0, 25000000)

#     #id_curso:str=""

#     @rx.event(background=True)
#     async def delete_user_by_id_persona(self,id_p,id_log:str):
#         async with self:
#             delete_user(id_p)
#             self.load_entries()
#             #self.items.clear()
#             #if self.tipo_user=="Tutor":
#             #    person_=delete_person_service(id_p)########## hay que hacer algunos ajustes
#             #    for P in person_:
#                     #self.users.append(P)
#                     #if U.tipo_u=='Administrador':
#                         #PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
#             #            PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=self.tipo_user,celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password")
#             #            self.items.append(PersoUsua)
#             #else:
#             #person_usuarios_ss=delete_user_id_p(id_p)########## hay que hacer algunos ajustes
#             #rx.redirect("/g_usuarios")    
            
#             #update_users_estado(id_p=id_p,id_log=int(id_log))

#             #self.load_entries(self.tipo_user)
#             #for P, U in person_usuarios_ss:
#                     #self.users.append(P)
#                     #if U.tipo_u=='Administrador':
#             #            PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
#              #           print("---------------                  ",PersoUsua.tipo_u)
#               #          self.items.append(PersoUsua)
#             #TableStateUsers.load_entries(TableStateUsers.tipo_user)
#             #self.users.clear()
            
#             #self.load_entries
#             #return rx.redirect("/g_usuarios")   ######probando
        

#     @rx.event(background=True)
#     async def cerrar_curso(self):
#         async with self:
#             try:
#                 fecha_actual = datetime.now()
#                 # print("fecha accct:::::     ",fecha_actual)
#                 # print(" fecha cad      :.   ",str(fecha_actual))
#                 # print("Curso _id : ",self.id_curso)
#                 # print("***************************************************************************************             players")
#                 # print(self.players)
#                 # print("***************************************************************************************************************")
#                 for est in self.players:
#                     if est.nota>50:
#                         # print("+++++++++++++++++")
#                         # print(est)
#                         # print("+++++++++++++++++")
#                         self.crear_certificado(Certificado(codigo_certificado=f"{est.id}-{est.curso_id}-{str(fecha_actual)}",historial_id=est.historial_id))
#                     self.actualizar_historial(Historial(id=est.historial_id,fecha_cierre=str(fecha_actual)))
                
#                 self.editar_curso(Curso(id=int(self.id_curso)))
#                 print("\n\n\n\n     se ha creado los certificados de estudiantes con nota mayor 50\n\n\n\n\n")
#                 #self.load_entries_detalleEstudianteInscrito_todo(self.id_curso)
#                 #rx.redirect("/") 
#             except BaseException as be:
#                     print(" error al cerrar el curso    ",be.args)
                    

#     def editar_curso(self,curso:Curso):
#         engine=connect()
#         with Session(engine) as session:

#             statement = select(Curso).where(Curso.id==curso.id)  
#             results = session.exec(statement)  
#             cur = results.one()  
#             print("curso 1:", cur)  

#             cur.estado="Finalizado"
            
#             session.add(cur)
#             session.commit()  
#             session.refresh(cur)


#     def crear_certificado(self,certificado_n:Certificado):
#         #def actualizar_historial(self,historial_nueva:Historial):
#         engine=connect()
#         with Session(engine) as session:

#             session.add(certificado_n)
#             session.commit()
#             session.refresh(certificado_n)
    
#     def actualizar_historial(self,historial_update:Historial):
#         #def actualizar_historial(self,historial_nueva:Historial):
#         engine=connect()
#         with Session(engine) as session:

#             statement = select(Historial).where(Historial.id==historial_update.id)  
#             results = session.exec(statement)  
#             histor = results.one()  
#             print("historial 1:", histor)  

#             histor.fecha_cierre=historial_update.fecha_cierre
            
#             session.add(histor)
#             session.commit()  

#             # session.add(certificado_n)
#             # session.commit()
#             # session.refresh(certificado_n)

            

#     @rx.event(background=True)
#     async def delete_user_by_id_persona_actualiza(self,id_p,id_log:str):
#         async with self:
#             #self.items.clear()
#             #if self.tipo_user=="Tutor":
#             #person_=delete_person_service(id_p)########## hay que hacer algunos ajustes
#             #    for P in person_:
#                     #self.users.append(P)
#                     #if U.tipo_u=='Administrador':
#                         #PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
#             #            PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=self.tipo_user,celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password")
#             #            self.items.append(PersoUsua)
#             #else:
#             #person_usuarios_ss=delete_user_id_p(id_p)########## hay que hacer algunos ajustes
#             #rx.redirect("/g_usuarios")    
#             update_users_estado(id_p=id_p,id_log=int(id_log))

#             #self.load_entries(self.tipo_user)
#             #for P, U in person_usuarios_ss:
#                     #self.users.append(P)
#                     #if U.tipo_u=='Administrador':
#             #            PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
#              #           print("---------------                  ",PersoUsua.tipo_u)
#               #          self.items.append(PersoUsua)
#             #TableStateUsers.load_entries(TableStateUsers.tipo_user)
#             #self.users.clear()
            
#             #self.load_entries
#             #return rx.redirect("/g_usuarios")   ######probando




#     @rx.var(cache=True)
#     def filtered_sorted_players(self) -> list[DetalleEstudianteInscrito]:
#         players = self.players

#         # Filter players based on selected item
#         if self.sort_value:
#             if self.sort_value in ["nombreee"]:
#                 players = sorted(
#                     players,
#                     key=lambda player: float(getattr(player, self.sort_value)),
#                     reverse=self.sort_reverse,
#                 )
#             else:
#                 players = sorted(
#                     players,
#                     key=lambda player: str(getattr(player, self.sort_value)).lower(),
#                     reverse=self.sort_reverse,
#                 )

#         # Filter players based on search value
#         if self.search_value:
#             search_value = self.search_value.lower()
#             players = [
#                 player
#                 for player in players
#                 if any(
#                     search_value in str(getattr(player, attr)).lower()
#                     for attr in [
#                          "nombre",
#                         "paterno",
#                         "materno",
#                         "ci",
#                         #"username", "email", "celular"
#                     ]
#                 )
#             ]

#         return players

#     @rx.var(cache=True)
#     def page_number(self) -> int:
#         return (self.offset // self.limit) + 1

#     @rx.var(cache=True)
#     def total_pages(self) -> int:
#         return (self.total_items // self.limit) + (
#             1 if self.total_items % self.limit else 0
#         )

#     @rx.var(cache=True, initial_value=[])
#     def get_current_page(self) -> list[DetalleEstudianteInscrito]:
#         start_index = self.offset
#         end_index = start_index + self.limit
#         return self.filtered_sorted_players[start_index:end_index]

#     def prev_page(self):
#         if self.page_number > 1:
#             self.offset -= self.limit

#     def next_page(self):
#         if self.page_number < self.total_pages:
#             self.offset += self.limit

#     def first_page(self):
#         self.offset = 0

#     def last_page(self):
#         self.offset = (self.total_pages - 1) * self.limit

#     # def load_entries_33333(self):
#     #     #df = pd.read_csv(nba_csv)
#     #     df = df.replace("", np.nan)  # Replace empty strings with NaN
#     #     self.players = [PersonaUsuario(**row) for _, row in df.iterrows()]
#     #     self.total_items = len(self.players)

#     # def cargar_estudiantes_a_la_lista(self) -> list[DetalleEstudianteInscrito]:
             
#     #     engine=connect()
#     #     with Session(engine) as session:
        
#     #         print("ccargar de la base ede datos  solo estudiantes")
#     #         query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
            
#     #         person_usuarios_ss = session.exec(query).all()
#     #         self.lista_estudiantes.clear()
#     #         #self.users.clear()
#     #         #if tipo_usuario!="Tutor":
#     #         for P, U in person_usuarios_ss:
#     #                 #self.users.append(P)
#     #                 #print("............................................................")
#     #                 PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
#     #                 #print(PersoUsua)
#     #                 self.lista_estudiantes.append(PersoUsua)
            
#     #         #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            

#     def load_entries_detalleEstudianteInscrito_todo(self) -> list[DetalleEstudianteInscrito]:
#         #self.id_curso=id_curso
#         """Get all users from the database."""
        
#         #print("--------------------------------               TabsState.tab_selected        ",f"{TabsState.getValue} ")
#         #print("--------------------------------             #################  self.tipo_user       ",self.tipo_user)
      
#         engine=connect()
#         with Session(engine) as session:
        
#             print("ccargar de la bas ede datos  si el tipo de usuario es vacio")
#             query = select(Persona,Usuario,Estudiante,Inscripcion,Pago,Curso,Historial).where(and_(Usuario.tipo_u=="Estudiante"
#                                                                                          ,Estudiante.usuario_id==Usuario.id
#                                                                                          ,Persona.id==Usuario.persona_id
#                                                                                          ,Estudiante.id==Inscripcion.estudiante_id
#                                                                                          ,Pago.id==Inscripcion.pago_id
#                                                                                          ,Curso.id==Inscripcion.curso_id
#                                                                                          #,Curso.estado=="En Curso"
#                                                                                          #,Curso.id==int(id_curso)

#                                                                                          ,Historial.estudiante_id==Estudiante.id
#                                                                                          ,Historial.curso_id==Curso.id

#                                                                                          ))
#             if self.search_value != "":
#                 search_value = (
#                     f"%{self.search_value.lower()}%"
#                 )
#                 #if tipo_usuario!="Tutor":
#                 query = query.where(
#                         or_(
#                             Persona.nombre.ilike(search_value),
#                             Persona.paterno.ilike(search_value),
#                             Persona.materno.ilike(search_value),
#                             Persona.ci.ilike(
#                                 search_value
#                             ),
                            
#                             # Usuario.username.ilike(search_value),
#                             # Usuario.email.ilike(search_value),
#                             # Usuario.celular.ilike(search_value),
#                         )
#                     )
                

#             if self.sort_value != "" and self.sort_value in ["nombre", "paterno", "materno", "ci"]:
#                 sort_column = getattr(
#                     Persona, self.sort_value,
                    
#                 )
#                 order = asc(sort_column)
#                 query = query.order_by(order)

            

#             if self.sort_reverse :                
#                 order = desc("paterno")
#                 query = query.order_by(order)
#             elif ~self.sort_reverse :  
#                 order = asc("paterno")
#                 query = query.order_by(order)

            

#             person_usuarios_ss = session.exec(query).all()
#             self.players.clear()
#             #self.users.clear()
#             #if tipo_usuario!="Tutor":
            
#             for P, U,ee ,ii ,pp , cc ,his in person_usuarios_ss:

#                     PersoUsua=DetalleEstudianteInscrito(id=ee.id
#                                                                                                       ,password=U.password
#                                                                                                       ,username=U.username
#                                                                                                       ,email=U.email
#                                                                                                     ,direccion=U.direccion
#                                                                                                     ,celular=U.celular

#                                                                                                     ,persona_id=P.id

#                                                                                                     ,tipo_u=U.tipo_u

#                                                                                                       ,ci=P.ci
#                                                                                                       ,nombre=P.nombre
#                                                                                                       ,paterno=P.paterno
#                                                                                                       ,materno=P.materno
#                                                                                                       ,sexo=P.sexo
#                                                                                                       ,fecha_n=P.fecha_n
                                                                                                        
#                                                                                                     ,id_estudiante=ee.id
#                                                                                                     ,nro_registro=ee.nro_registro
#                                                                                                     ,usuario_id=ee.usuario_id
                                                                                                    
#                                                                                                     ,inscripcion_id=ii.id
#                                                                                                     ,fecha_inscripcion=ii.fecha

#                                                                                                     ,pago_id=pp.id
#                                                                                                     ,saldo=pp.saldo
#                                                                                                     ,token=pp.token
#                                                                                                     ,pago_total=pp.pago_total

#                                                                                                     ,curso_id=cc.id
                                                                                                    

#                                                                                                         ####  historial
#                                                                                                     ,historial_id=his.id
#                                                                                                     ,fecha_evaluacion=his.fecha_evaluacion
#                                                                                                     ,nota=his.nota
#                                                                                                     #estudiante_id:int
#                                                                                                     #curso_id:int
#                                                                                                     ,fecha_cierre=his.fecha_cierre
                                                                                                    
#                                                                                                     )
#                     self.players.append(PersoUsua)

                                                                                                    
                
#             #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

#             self.total_items = len(self.players)
#             ###########################################
            



#     def toggle_sort(self):
#         self.sort_reverse = not self.sort_reverse
#         self.load_entries_detalleEstudianteInscrito_todo()


#     def add_selected(self, list_name: str, item: str):
#         self.selected_items[list_name].append(item)

#     def remove_selected(self, list_name: str, item: str):
#         self.selected_items[list_name].remove(item)

#     # def add_all_selected(self, list_name: str):
#     #     self.selected_items[list_name] = list(all_items[list_name])

#     # def clear_selected(self, list_name: str):
#     #     self.selected_items[list_name].clear()

#     # def random_selected(self, list_name: str):
#     #     self.selected_items[list_name] = np.random.choice(
#     #         all_items[list_name],
#     #         size=np.random.randint(1, len(all_items[list_name]) + 1),
#     #         replace=False,
#     #     ).tolist()


# ###############

# #############################  conexion a base de datos
# def update_users_estado(id_p:int,id_log:int):
#     engine=connect()
#     with Session(engine) as session:
#             query=select(Usuario).where(Usuario.persona_id==id_p) 
#             results = session.exec(query)  
#             user = results.one()  
#             print("uuuuuu  vuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu:", user)  
#             user.estado=False
#             session.add(user)  

#             statement = select(Registro).where(Registro.usuario_id==user.id)  
#             results = session.exec(statement)  
#             registro_1 = results.one()  
#                 #print("persona 1:", person) 
#             registro_1.estado=False
#             session.add(registro_1) 

#             fecha_actual = datetime.now() 
#             print("                          se ha eliminado un usuario: ",fecha_actual)
#             print(f"      elimino el administrador con el id :{id_log} Admin")
#             #reg=Registro(administrador_id=id_log,usuario_id=user.id,fecha_r=str(fecha_actual))
#                     #create_un_registro(reg)
#             #session.add(reg)

#             session.commit()  
#             session.refresh(user)  
# ########  eliminar persona
# def delete_person(id_p:int):
#     engine=connect()
#     with Session(engine) as session:
#         query=select(Persona).where(Persona.id==id_p)
#         person_delete=session.exec(query).one()
#         session.delete(person_delete)
#         session.commit()
#         query=select(Persona)
#         return session.exec(query).all()
    
# def delete_user(id_p:int):
#     engine=connect()
#     with Session(engine) as session:
#             query=select(Persona).where(Persona.id==id_p)
#             user = session.exec(query).first()
#             session.delete(user)
#             session.commit()