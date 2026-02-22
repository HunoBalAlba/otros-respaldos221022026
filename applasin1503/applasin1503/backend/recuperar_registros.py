import reflex as rx

from .connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc

from typing import Dict
from reflex.components.radix.themes.base import LiteralAccentColor


from ..model.curso_model import Curso

class RecuperarRegistros(rx.State):
    lista_cursos_id:list[int]

    def select_cursos_vigentes(self)->list[int]:
     
        engine=connect()
        with Session(engine) as session:
            
            print("cargandoi                select_paquetes_vigentes               ***")
            query = select(Curso).where(Curso.estado=="En Curso")
            
            person_usuarios_ss = session.exec(query).all()
            #lista_cursos_data.clear()
            #lista_int:list[str]
            self.lista_cursos_id.clear()
            #if tipo_usuario!="Tutor":
            
            for C in person_usuarios_ss:
                    #self.users.append(P)
                    self.lista_cursos_id.append(C.id)
                    #print("............................................................")
                    #PersoUsua=PersonaUsuario(ci=P.ci,nombre=P.nombre,paterno=P.paterno,materno=P.materno,sexo=P.sexo,fecha_n=P.fecha_n,id_persona=P.id,tipo_u=U.tipo_u,celular=U.celular,direccion=U.direccion,email=U.email,username=U.username,password=U.password,persona_id=U.persona_id)
                    #print(PersoUsua)
                    #lista_cursos_vigentes.append(C)
                    #print(C)

            return self.lista_cursos_id