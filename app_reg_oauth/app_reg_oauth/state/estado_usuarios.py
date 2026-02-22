import reflex as rx
from typing import List
from sqlmodel import select,Session
from ..models.modelos_db import Usuario,Persona


from ..backend.conexion import engine


class EstadoGestionUsuarios(rx.State):
    """Estado para la gestión de usuarios."""
    usuarios: List[Usuario] = []
    pagina_actual: int = 1
    items_por_pagina: int = 10
    total_usuarios: int = 0
    consulta_busqueda: str = ""
    mensaje_error: str = ""
    mensaje_exito: str = ""
    
    @rx.var
    def total_paginas(self) -> int:
        return -(-self.total_usuarios // self.items_por_pagina)
    
    @rx.event
    async def cargar_usuarios(self):
        """Carga la lista de usuarios con paginación y búsqueda."""
        with Session(engine) as sesion:
            consulta = select(Usuario)
            
            if self.consulta_busqueda:
                busqueda = f"%{self.consulta_busqueda}%"
                consulta = consulta.where(
                    Usuario.tipo_usuario.ilike(busqueda) | 
                    Usuario.correo.ilike(busqueda)
                )
            
            self.total_usuarios = len(sesion.exec(consulta).all())
            
            consulta = consulta.offset(
                (self.pagina_actual - 1) * self.items_por_pagina
            ).limit(self.items_por_pagina)
            
            self.usuarios = sesion.exec(consulta).all()
    

    ## funcion que sera eliminada
    @rx.event
    async def crear_usuario(self, datos_formulario: dict):
        """Crea un nuevo usuario."""
        try:
            ##################
            with Session(engine) as sesion:
                #print("se ha conectado correctamente ")
                # Verificar si el usuario ya existe
                usuario_existente = sesion.exec(
                    select(Usuario).where(
                        (Usuario.correo == datos_formulario["email"]) #|
                        #(Usuario.nombre_usuario == datos_formulario["nombre_usuario"])
                    )
                ).first()
                #print("verificando si el usuario existe : ...")
                if usuario_existente:
                    self.error_registro = "Usuario o email ya registrado"
                    return
                #print("ingresando a crear usuario")
                # Crear nuevo usuario
                ########################################################################################
                # nuevo_usuario = Usuario(
                #     nombre_completo=datos_formulario["nombre_completo"],
                #     nombre_usuario=datos_formulario["nombre_usuario"],
                #     email=datos_formulario["email"],
                #     contrasena_hash=Usuario.hashear_contrasena(
                #         datos_formulario["contrasena"]
                #     )
                # )

                perona_nueva=Persona(ci=datos_formulario["email"],
                                     nombres=datos_formulario["nombre_usuario"],
                                     paterno="Paterno",
                                     materno="Materno",
                                     genero="Sin definir")
                sesion.add(perona_nueva)
                sesion.commit()
                persona_reciente = sesion.query(Persona).filter(Persona.ci == datos_formulario["email"]).first()
                    
                    
                usuario_Nuevo=Usuario(tipo_usuario="Estudiante", 
                                      persona_id=persona_reciente.id,
                                      correo=datos_formulario["email"],
                                      contrasena=Usuario.hashear_contrasena(
                                            datos_formulario["contrasena"]
                                        ),
                                      esta_activo=True
                                      
                                      )
                sesion.add(usuario_Nuevo)
                sesion.commit()

                    # asignando id de quien modifico el tipo de usuario

                usuario_reciente = sesion.query(Usuario).filter(Usuario.correo == datos_formulario["email"]).first()
                usuario_reciente.administrador_id=usuario_reciente.id




                ###########################################################################################
                sesion.add(usuario_reciente)
                sesion.commit()
                sesion.refresh(usuario_reciente)
                #print("se ha adicionado un usuario")
            ############################
            # usuario = Usuario(
            #     nombre_usuario=datos_formulario["nombre_usuario"],
            #     email=datos_formulario["email"],
            #     contrasena_hash=Usuario.hashear_contrasena(
            #         datos_formulario["contrasena"]
            #     ),
            #     es_admin=datos_formulario.get("es_admin", False)
            # )
            # with Session(engine) as sesion:
            #     sesion.add(usuario)
            #     sesion.commit()
            await self.cargar_usuarios()
            self.mensaje_exito = "Usuario creado exitosamente"
            return rx.window_alert("Usuario creado exitosamente")
        except Exception as e:
            #print(f"++++++++++++++++++++             Error al crear usuario: {str(e)}")
            self.mensaje_error = f"Error al crear usuario: {str(e)}"
            return rx.window_alert(f"Error al crear usuario: {str(e)}")

    #revisar         
    @rx.event
    async def eliminar_usuario_en_pruebas(self, correo: str):
        """Elimina un usuario."""
        # try:
        #     with Session(engine) as sesion:
        #         usuario = sesion.exec(
        #             select(Usuario).where(
        #                 Usuario.nombre_usuario == nombre_usuario
        #             )
        #         ).first()
        #         if usuario:
        #             sesion.delete(usuario)
        #             sesion.commit()
        #             self.mensaje_exito = "Usuario eliminado exitosamente"
        #         else:
        #             self.mensaje_error = "Usuario no encontrado"
        #     await self.cargar_usuarios()
        # except Exception as e:
        #     self.mensaje_error = f"Error al eliminar usuario: {str(e)}"
    
    @rx.event
    async def pagina_siguiente(self):
        """Avanza a la siguiente página."""
        if self.pagina_actual < self.total_paginas:
            self.pagina_actual += 1
            await self.cargar_usuarios()
    
    @rx.event
    async def pagina_anterior(self):
        """Retrocede a la página anterior."""
        if self.pagina_actual > 1:
            self.pagina_actual -= 1
            await self.cargar_usuarios()