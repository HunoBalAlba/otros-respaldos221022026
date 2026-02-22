
import reflex as rx
from typing import List, Optional
import sqlmodel
from datetime import datetime, timedelta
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
    paterno: str 
    materno: str
    genero: str
    #usuarios: List["Usuario"] = sqlmodel.Relationship(back_populates="persona")


class Usuario(rx.Model, table=True):
    __tablename__ = "usuario"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    tipo_usuario: str
    persona_id: UUID = Field(foreign_key="persona.id")
    correo: str
    contrasena: str
    esta_activo: bool
    administrador_id: UUID = Field(foreign_key="usuario.id")
    
    #persona: Persona = sqlmodel.Relationship(back_populates="usuarios")
    #tokens: List["TokenRecuperacion"] = sqlmodel.Relationship(back_populates="usuario")
    #oauth: List["UsuarioOauth"] = sqlmodel.Relationship(back_populates="usuario")
    @staticmethod
    def hashear_contrasena(contrasena: str) -> str:
        return bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()
        
    def verificar_contrasena(self, contrasena: str) -> bool:
        return bcrypt.checkpw(
            contrasena.encode(), 
            self.contrasena.encode()
        )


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

class UsuarioOauth(rx.Model, table=True):
    __tablename__ = "usuario_oauth"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    usuario_id: UUID = Field(foreign_key="usuario.id")
    nombre_completo: str
    auth_google_id: str
    fecha_creacion: datetime
    
    #usuario: Usuario = sqlmodel.Relationship(back_populates="oauth")




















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
#     materno: str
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