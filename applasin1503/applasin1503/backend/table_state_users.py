import reflex as rx
from typing import Union, List
import csv


from datetime import date
from datetime import datetime

from ..backend.connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc

from ..model.p_u_model import PersonaUsuario
from ..model.administrador_model import Administrador
from ..model.estudiante_model import Estudiante
from ..model.instructor_model import Instructor

#from ..backend.tabs_state_users import TabsState


from ..model.usuario_model import Usuario
#from ...service.user_service import select_all_user_service,select_user_by_email_service,create_user_service,delete_user_service

from ..model.person_model import Persona
#from ..service.person_service import select_all_person_service,select_person_by_ci_service,select_person_by_ci_service_one,create_person_service,delete_person_service,create_person_service_get_only_person,delete_person_service_get_only_person

from ..model.p_u_model import PersonaUsuario
#from ..service.p_u_service import select_all_personas_usuarios_service,delete_user_service_id_p

from ..model.registrar_p_a_model import Registro


class TableStateUsers(rx.State):
    """The state class."""

    items: List[PersonaUsuario] = []

    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    total_items: int = 0
    offset: int = 0
    limit: int = 12  # Number of rows per page
    
    tipo_user:str=""


    @rx.event(background=True)
    async def delete_user_by_id_persona(self,id_p,id_log:str):
        async with self:
            #self.items.clear()
            #if self.tipo_user=="Tutor":
            #    person_=delete_person_service(id_p)########## hay que hacer algunos ajustes
            #    for P in person_:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
                        #PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
            #            PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=self.tipo_user,celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password")
            #            self.items.append(PersoUsua)
            #else:
            #person_usuarios_ss=delete_user_id_p(id_p)########## hay que hacer algunos ajustes
            #rx.redirect("/g_usuarios")    
            update_users_estado(id_p=id_p,id_log=int(id_log))

            self.load_entries(self.tipo_user)
            #for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #if U.tipo_u=='Administrador':
            #            PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
             #           print("---------------                  ",PersoUsua.tipo_u)
              #          self.items.append(PersoUsua)
            #TableStateUsers.load_entries(TableStateUsers.tipo_user)
            #self.users.clear()
            
            #self.load_entries
            #return rx.redirect("/g_usuarios")   ######probando

    
    @rx.var(cache=True)
    def filtered_sorted_items(self) -> List[PersonaUsuario]:
        items = self.items

        # Filter items based on selected item
        if self.sort_value:
            if self.sort_value in ["celularrr"]:
                items = sorted(
                    items,
                    key=lambda item: float(getattr(item, self.sort_value)),
                    reverse=self.sort_reverse,
                )
            else:
                items = sorted(
                    items,
                    key=lambda item: str(getattr(item, self.sort_value)).lower(),
                    reverse=self.sort_reverse,
                )

        # Filter items based on search value
        if self.search_value:
            search_value = self.search_value.lower()
            items = [
                item
                for item in items
                if any(
                    search_value in str(getattr(item, attr)).lower()
                    for attr in [
                        "nombre",
                        "paterno",
                        "materno",
                        "ci",
                        "username", "email", "celular"
                    ]
                )
            ]

        return items
    

    @rx.var(cache=True)
    def page_number(self) -> int:
        return (self.offset // self.limit) + 1

    @rx.var(cache=True)
    def total_pages(self) -> int:
        return (self.total_items // self.limit) + (
            1 if self.total_items % self.limit else 0
        )

    @rx.var(cache=True, initial_value=[])
    def get_current_page(self) -> list[PersonaUsuario]:
        start_index = self.offset
        end_index = start_index + self.limit
        return self.filtered_sorted_items[start_index:end_index]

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

    '''
    def load_entries(self):
        with open("items.csv", mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            self.items = [Item(**row) for row in reader]
            self.total_items = len(self.items)

    '''
    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries(self.tipo_user)

    def load_entries(self,tipo_usuario:str) -> list[PersonaUsuario]:
        """Get all users from the database."""
        
        #print("--------------------------------               TabsState.tab_selected        ",f"{TabsState.getValue} ")
        print("--------------------------------             #################  self.tipo_user       ",self.tipo_user)
        #self.tipo_user=f"{TabsState.valuee}  clicked !"
        #TabsState.valuee=""

        #TableStateUsers.load_entries(TableStateUsers.tipo_user)
        engine=connect()
        with Session(engine) as session:
        #with rx.session() as session:
            if tipo_usuario==".":
                print("ccargar de la bas ede datos  si el tipo de usuario es ..................................")
                query = select(Persona,Usuario).join(Usuario).join(Registro).where(Registro.estado==True).where(Usuario.persona_id==Persona.id) 
            elif tipo_usuario!="":
                query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u==tipo_usuario).join(Registro).where(Registro.estado==True).where(Usuario.persona_id==Persona.id) 
            elif tipo_usuario!="" and self.tipo_user!=tipo_usuario:
                query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u==self.tipo_user).join(Registro).where(Registro.estado==True).where(Usuario.persona_id==Persona.id) 
            elif self.tipo_user!=tipo_usuario :
                query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u==self.tipo_user).join(Registro).where(Registro.estado==True).where(Usuario.persona_id==Persona.id) 
            else:
                print("ccargar de la bas ede datos  si el tipo de usuario es vacio")
                query = select(Persona,Usuario).join(Usuario).join(Registro).where(Registro.estado==True).where(Usuario.persona_id==Persona.id) 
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
                #else:
                    #query = query.where(
                       # or_(
                       #     Persona.nombre.ilike(search_value),
                       #     Persona.paterno.ilike(search_value),
                        #    Persona.materno.ilike(search_value),
                         #   Persona.ci.ilike(                                search_value                            ),
                        #)
                   # )

            if self.sort_value != "" and self.sort_value in ["nombre", "paterno", "materno", "ci"]:
                sort_column = getattr(
                    Persona, self.sort_value,
                    
                )
                order = asc(sort_column)
                query = query.order_by(order)

            if tipo_usuario!="Tutor":
                if self.sort_value != "" and self.sort_value in ["username", "email", "celular"]:
                    sort_column = getattr(
                        Usuario, self.sort_value,
                        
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
            self.items.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #print("............................................................")
                    PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,estado=U.estado,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    self.items.append(PersoUsua)
            #else:
                #for P in person_usuarios_ss:
                    #self.users.append(P)
                    #print("............................................................")
                    
                    #PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u="Tutor",celular="U.celular",estado="U.estado",direccion="U.direccion",email="U.email",username="U.username",password="U.password",persona_id=P.id)
                    #print(PersoUsua)
                    #self.items.append(PersoUsua)
            #self.items = [PersonaUsuario(**row) for row in reader]
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")
            #print(self.items)
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            self.total_items = len(self.items)
            if tipo_usuario!="":
                self.tipo_user=tipo_usuario
            ###########################################
            


    def sort_values(self, sort_value):
        self.sort_value = sort_value
        self.load_entries(self.tipo_user)

    def filter_values(self, search_value):
        self.search_value = search_value
        self.load_entries(self.tipo_user)

    def cargar_despues_de_limpiar_caja_buscar(self):
        self.setvar("search_value", "")
        self.load_entries(self.tipo_user)
        #self.filter_values()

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

def delete_user_id_p(id_p:int):
    engine=connect()
    with Session(engine) as session:
        

        query=select(Usuario).where(Usuario.persona_id==id_p)
        user_delete=session.exec(query).one()
        session.delete(user_delete)
        session.commit()

        query=select(Persona).where(Persona.id==id_p)
        user_delete=session.exec(query).one()
        session.delete(user_delete)
        session.commit()

        
        #query=select(Persona,Usuario).where(Persona.id==Usuario.persona_id)
        #return session.exec(query).all()
    
    ################

# def delete_administrador_id_p(id_p:int):
#     engine=connect()
#     with Session(engine) as session:
        
#         query=select(Administrador).where(Administrador.usuario_id==id_u)
#         user_delete=session.exec(query).one()
#         session.delete(user_delete)
#         session.commit()

#         query=select(Usuario).where(Usuario.persona_id==id_p)
#         user_delete=session.exec(query).one()
#         session.delete(user_delete)
#         session.commit()

#         query=select(Persona).where(Persona.id==id_p)
#         user_delete=session.exec(query).one()
#         session.delete(user_delete)
#         session.commit()

        
#         query=select(Persona,Usuario).where(Persona.id==Usuario.persona_id)
#         return session.exec(query).all()
    

def eliminar_administrador(id_u:int):
    engine=connect()
    with Session(engine) as session:
        
        query=select(Administrador).where(Administrador.usuario_id==id_u)
        user_delete=session.exec(query).one()
        session.delete(user_delete)
        session.commit()
        #session.refresh(est)