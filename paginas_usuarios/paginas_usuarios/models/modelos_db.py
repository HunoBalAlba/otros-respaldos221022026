
import reflex as rx
from typing import List, Optional
import sqlmodel
from datetime import datetime, timedelta,date
from uuid import UUID, uuid4
import bcrypt

from sqlmodel import Relationship,Field, create_engine, Session,select

# # Definir enum para tipo_usuario
# class TipoUsuario(str, enum.Enum):
#     SUPERADMINISTRADOR = "superadministrador"
#     ADMINISTRADOR = "administrador"
#     INSTRUCTOR = "instructor" 
#     ESTUDIANTE = "estudiante"

# Definir modelos
class Persona(rx.Model, table=True):
    __tablename__ = "persona"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    ci: str
    nombres: str
    paterno: str | None = None
    materno: str | None = None
    genero: str
    celular:str
    esta_eliminado: bool = Field(default=False)
    fecha_registro: datetime
    esta_modificado: bool = Field(default=False)
    registrador_id: Optional[UUID] = None
    registro_id: Optional[UUID] = None

class Usuario(rx.Model, table=True):
    __tablename__ = "usuario"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    foto_perfil: Optional[bytes] = None
    persona_id: UUID = Field(foreign_key="persona.id")
    correo: str
    contrasena: str
    esta_activo: bool
    
    esta_eliminado: bool = Field(default=False)
    
    @staticmethod
    def hashear_contrasena(contrasena: str) -> str:
        return bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()
        
    def verificar_contrasena(self, contrasena: str) -> bool:
        return bcrypt.checkpw(
            contrasena.encode(), 
            self.contrasena.encode()
        )
class Instructor(rx.Model, table=True):
    __tablename__ = "instructor"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    usuario_id: UUID = Field(foreign_key="usuario.id")
    especialidad: str
    enlace_cv :str
    nro_contrato :str

    #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool=Field(default=False)
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None

class Estudiante(rx.Model, table=True):
    __tablename__ = "estudiante"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    usuario_id: UUID = Field(foreign_key="usuario.id")
    nro_registro: str
    #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool=Field(default=False)
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None

class Administrador(rx.Model, table=True):
    __tablename__ = "administrador"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    usuario_id: UUID = Field(foreign_key="usuario.id")
    turno_trabajo: str
    #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool=Field(default=False)
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None

class Rol(rx.Model, table=True):
    __tablename__ = "rol"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    tipo_usuario: str

class UsuarioTieneRol(rx.Model, table=True):
    __tablename__ = "usuario_tiene_rol"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    usuario_id: UUID = Field(foreign_key="usuario.id")
    rol_id: UUID = Field(foreign_key="rol.id")

    esta_eliminado: bool = Field(default=False)
    fecha_registro: datetime
    esta_modificado: bool = Field(default=False)
    registrador_id: Optional[UUID] = Field(default=None, foreign_key="usuario.id")
    registro_id: Optional[UUID] = None


class UsuarioOauth(rx.Model, table=True):
    __tablename__ = "usuario_oauth"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    usuario_id: UUID = Field(foreign_key="usuario.id")
    nombre_completo: str
    auth_google_id: str
    fecha_registro: datetime
    
    #usuario: Usuario = sqlmodel.Relationship(back_populates="oauth")


class TokenRecuperacion(rx.Model, table=True):
    __tablename__ = "tokens_recuperacion"
    id: UUID = Field(default_factory=uuid4, primary_key=True) 
    #usuario_id: UUID = Field(foreign_key="usuario.id")
    token: str
    fecha_creacion: datetime
    fecha_expiracion: datetime
    usado: bool
    
    #usuario: Usuario = Relationship(back_populates="tokens")
class RecuperarCrearCuenta(rx.Model, table=True):
    __tablename__ = "recuperar_crear_cuenta"
    id: UUID = Field(default_factory=uuid4, primary_key=True) 
    usuario_id: UUID = Field(foreign_key="usuario.id")
    
    token_recuperacion_id: UUID = Field(foreign_key="tokens_recuperacion.id")
    
    #usuario: Usuario = Relationship(back_populates="tokens")


# class Customer(rx.Model, table=True):  # type: ignore
#     """The customer model."""

#     customer_name: str
#     email: str
#     age: int
#     gender: str
#     location: str
#     job: str
#     salary: int



class UbicacionGps(rx.Model, table=True):
    __tablename__ = "ubicacion_gps"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    latitud: str
    longitud: str
    descripcion: str
    esta_usado: bool
    #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None

class Laboratorio(rx.Model, table=True):
    __tablename__ = "laboratorio"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    cupo: int
    nombre: str
    direccion: str
    ubicacion_gps_id: UUID = Field(foreign_key="ubicacion_gps.id")
    #ubicacion_gps: UbicacionGps = Relationship()


class Costo(rx.Model, table=True):
    __tablename__ = "costo"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    monto :int
    moneda :str
    descripcion :str

class Institucion(rx.Model, table=True):
    __tablename__ = "institucion"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    universidad :str
    facultad :str
    carrera :str
    
    nombre_institucion :str
    sigla_institucion :str    
    celular :str

    correo:str
    direccion :str
    detalle :str

class Archivo(rx.Model, table=True):
    __tablename__ = "archivo"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    nombre :str
    extension :str
    tamano_bytes :float
    
    es_elegido:bool=False
        #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None




class Paquete(rx.Model, table=True):
    __tablename__ = "paquete"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    titulo :str
    nivel :str
    descripcion :str

            #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None






class PaqueteTieneArchivo(rx.Model, table=True):
    __tablename__ = "paquete_tiene_archivo"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    fecha_registro :datetime
    tipo_uso_archivo:str

    archivo_id : UUID = Field(foreign_key="archivo.id")
    paquete_id : UUID = Field(foreign_key="paquete.id")
    registrador_id : Optional[UUID] = None
	
        #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool=False
    #fecha_hora_registro:datetime
    esta_modificado: bool=False
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None



class CursoPublicado(rx.Model, table=True):
    __tablename__ = "curso_publicado"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    paralelo:str
    duracion:str
	
    fecha_inicio:date
    fecha_conclucion : date
	
    horas_por_dia :str
    modalidad  :str
    descripcion :str	

    esta_cerrado :bool
        
    # costo_id  : UUID = Field(foreign_key="costo.id")
    # paquete_id : UUID = Field(foreign_key="paquete.id")
    # institucion_id : UUID = Field(foreign_key="institucion.id")
    # instructor_id : UUID = Field(foreign_key="instructor.id")

    #     #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    # esta_eliminado: bool=False
    # fecha_hora_registro:datetime
    # esta_modificado: bool=False
    # registrador_id :Optional[UUID] = None
    # registro_id : Optional[UUID] = None


class Horario(rx.Model, table=True):
    __tablename__ = "horario"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    codigos_de_celda :str
    #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None

class CursoTieneLaboratorioHorario(rx.Model, table=True):
    __tablename__ = "curso_tiene_laboratorio_horario"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    curso_id : UUID = Field(foreign_key="curso.id")
    horario_id : UUID = Field(foreign_key="horario.id")
    laboratorio_id : UUID = Field(foreign_key="laboratorio.id")
    #	---------------- DATOS SOBRE LA INFORMACION DEL REGISTRO
    esta_eliminado: bool
    fecha_hora_registro:datetime
    esta_modificado: bool
    registrador_id :Optional[UUID] = None
    registro_id : Optional[UUID] = None



# import reflex as rx
# from typing import List, Optional
# import sqlmodel
# from datetime import datetime, timedelta
# from uuid import UUID, uuid4
# import bcrypt

# from sqlmodel import Relationship,Field, create_engine, Session,select

# # # Definir enum para tipo_usuario
# # class TipoUsuario(str, enum.Enum):
# #     SUPERADMINISTRADOR = "superadministrador"
# #     ADMINISTRADOR = "administrador"
# #     INSTRUCTOR = "instructor" 
# #     ESTUDIANTE = "estudiante"

# # Definir modelos
# class Persona(rx.Model, table=True):
#     __tablename__ = "persona"
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     ci: str
#     nombres: str
#     paterno: str 
#     materno: strusuarios
#     genero: str
#     #usuarios: List["Usuario"] = sqlmodel.Relationship(back_populates="persona")


# class Usuario(rx.Model, table=True):
#     __tablename__ = "usuario"
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     tipo_usuario: str
#     persona_id: UUID = Field(foreign_key="persona.id")
#     correo: str
#     contrasena: str
#     esta_activo: bool
#     administrador_id: UUID = Field(foreign_key="usuario.id")
    
#     #persona: Persona = sqlmodel.Relationship(back_populates="usuarios")
#     #tokens: List["TokenRecuperacion"] = sqlmodel.Relationship(back_populates="usuario")
#     #oauth: List["UsuarioOauth"] = sqlmodel.Relationship(back_populates="usuario")

#     @staticmethod
#     def hashear_contrasena(contrasena: str) -> str:
#         return bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()
        
#     def verificar_contrasena(self, contrasena: str) -> bool:
#         return bcrypt.checkpw(
#             contrasena.encode(), 
#             self.contrasena.encode()
#         )

# class TokenRecuperacion(rx.Model, table=True):
#     __tablename__ = "tokens_recuperacion"
#     id: UUID = Field(default_factory=uuid4, primary_key=True) 
#     usuario_id: UUID = Field(foreign_key="usuario.id")
#     token: str
#     fecha_creacion: datetime
#     fecha_expiracion: datetime
#     usado: bool
    
#     #usuario: Usuario = Relationship(back_populates="tokens")

# class UsuarioOauth(rx.Model, table=True):
#     __tablename__ = "usuario_oauth"
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     usuario_id: UUID = Field(foreign_key="usuario.id")
#     nombre_completo: str
#     auth_google_id: str
#     fecha_creacion: datetime
    
#     #usuario: Usuario = sqlmodel.Relationship(back_populates="oauth")




















# # import reflex as rx
# # from datetime import datetime
# # import bcrypt
# # from sqlmodel import Field, Column, DateTime
# # from typing import Optional
# # from uuid import UUID, uuid4

# # class Usuario(rx.Model, table=True):
# #     id: UUID = Field(default_factory=uuid4, primary_key=True)
# #     nombre_usuario: str = Field(unique=True, index=True)
# #     email: str = Field(unique=True, index=True)
# #     contrasena_hash: Optional[str] = None
# #     es_admin: bool = Field(default=False)
# #     esta_activo: bool = Field(default=True)
# #     fecha_creacion: datetime = Field(
# #         default_factory=datetime.utcnow,
# #         sa_column=Column(DateTime(timezone=True))
# #     )
# #     auth_google_id: Optional[str] = Field(default=None, unique=True)
# #     nombre_completo: Optional[str] = None
# #     foto_perfil: Optional[str] = None
    
# #     @staticmethod
# #     def hashear_contrasena(contrasena: str) -> str:
# #         return bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()
        
# #     def verificar_contrasena(self, contrasena: str) -> bool:
# #         return bcrypt.checkpw(
# #             contrasena.encode(), 
# #             self.contrasena_hash.encode()
# #         )