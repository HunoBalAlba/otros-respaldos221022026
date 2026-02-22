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
from ..model.song_model import SongModel

class PagoEfectivoState(rx.State):
    """The state class."""

    items: List[PersonaUsuario] = []

    search_value: str = ""

    monto: int = 0
    saldo: int = 0

    a_cuenta: int = 0
    
    nombre_completo:str=""
    ci:str=""
    curso_actual:str=""

    seleccion_paquete=""

    

    persona_id:int=-1
    id_admin:int=-1
    
    nombre:str=""
    paterno:str=""
    materno:str=""
    ci:str=""
    tipo_u:str=""


    #lis_songs:List[SongModel]={
    lis_songs:List[List[str]]=[["The Less I Know", "T", "Rock"],
                ["Breathe Deeper", "ZB", "Rock"],
                ["Let It Happen", "TF", "Rock"],
                ["Borderline", "ZB", "Pop"],
                ["Lost In Yesterday", "TO", "Rock"],
                ["Is It True", "TO", "Rock"],
    ]
    #lis_songs:List[SongModel]=[]

    list_usuario:List[PersonaUsuario]=[]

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
        
        print("nombre completo: ", self.nombre)

    def cagar_lista(self):
        self.lis_songs.append()
