import reflex as rx
#from .player import Player
from ..model.p_u_model import PersonaUsuario

from ..model.usuario_model import Usuario
from ..model.person_model import Persona
from ..model.p_u_model import PersonaUsuario
from ..model.registrar_p_a_model import Registro

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc

from datetime import date
from datetime import datetime

#from .data_items import all_items
#import pandas as pd
import numpy as np
from typing import List, Dict

#nba_csv = "nbastats.csv"


class CobrarDineroState(rx.State):
    """The app state."""


    search_value: str = ""

    lista_estudiantes:list[PersonaUsuario]=[]


    nombre_completo:str=""

    persona_id:int=-1
    id_admin:int=-1
    
    nombre:str=""
    paterno:str=""
    materno:str=""
    ci:str=""
    tipo_u:str=""


    def cambiar_nombre(self,persona_id,id_admin,nombre,paterno,materno,ci,tipo_u):
        print("id persona: ", persona_id)
        print(" id admin: ", id_admin)
        self.persona_id=persona_id
        self.id_admin=id_admin
        self.nombre=nombre
        self.paterno=paterno
        self.materno=materno
        self.ci=ci
        self.tipo_u=tipo_u
        self.nombre_completo=nombre+" "+paterno+" "+materno
        
        print("nombre completo: ", self.nombre_completo)



    @rx.var
    def getListaEstudiantes(self) -> List[PersonaUsuario]:
        return self.lista_estudiantes
    @rx.var(cache=True)
    def filtered_sorted_items(self) -> List[PersonaUsuario]:
        items = self.lista_estudiantes

        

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
                    ]
                )
            ]

        return items

    #@rx.var(cache=True, initial_value=[])
    #@rx.var
    def obtener_lista_estudiantes(self) -> list[PersonaUsuario]:

        engine=connect()
        with Session(engine) as session:
        
            print("ccargar de la bas ede         cobrar dinero     datos obtener_lista_estudiantes ")
            query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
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
                            #Usuario.email.ilike(search_value),
                            
                        )
                    )
                
            person_usuarios_ss = session.exec(query).all()
            self.lista_estudiantes.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #print("............................................................")
                    PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    self.lista_estudiantes.append(PersoUsua)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

            
        return  self.lista_estudiantes

    def cargar_estudiantes_a_la_lista(self) -> list[PersonaUsuario]:
             
        engine=connect()
        with Session(engine) as session:
        
            print("cobrar dinero ------------ de la base ede datos  solo estudiantes")
            query = select(Persona,Usuario).join(Usuario).where(Usuario.tipo_u=="Estudiante")
            
            person_usuarios_ss = session.exec(query).all()
            self.lista_estudiantes.clear()
            #self.users.clear()
            #if tipo_usuario!="Tutor":
            for P, U in person_usuarios_ss:
                    #self.users.append(P)
                    #print("............................................................")
                    PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    self.lista_estudiantes.append(PersoUsua)
            
            #print("::::::::::::::::                                              ::::::::::::::::::::::::::::::::::::::")

      