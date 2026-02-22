import reflex as rx
from ..service.auth import registrar_usuario, autenticar_usuario

class EstadoGlobal(rx.State):
    ci:str=""
    nombres: str = ""
    primer_apellido:str=""
    segundo_apellido:str=""
    email: str = ""
    contraseña: str = ""
    confirmar_contraseña:str=""
    tipo_usuario: str = "Estudiante"

    error: bool = False

    ver_contraseña:bool=False


    @rx.event
    def obt_contraseña(self)->str:
        #print(self.ver_contraseña)
        return self.contraseña

    @rx.event
    def evento_ver_contraseña(self, value: bool):
        print(self.ver_contraseña)
        print(self.contraseña)
        self.ver_contraseña = value

    # Validar el correo electrónico
    def validar_email(self):
        self.error = not ("@" in self.email and "." in self.email)
        print("self.error",self.error)
    @rx.event
    def inicializar_valores_por_defecto(self):
        self._set_var("ci","")
        self._set_var("nombres", "")
        self._set_var("primer_apellido", "")
        self._set_var("segundo_apellido", "")
        self._set_var("email", "")
        self._set_var("contraseña", "")
        self._set_var("confirmar_contraseña", "")
        self._set_var("tipo_usuario","Estudiante")

        self._set_var("error",False)

    #ver_contraseña:bool=False
    # Registrar un nuevo usuario
    def registrar(self):
        print("self.error",self.error)
        
        if not self.error:
            if registrar_usuario(self.ci
                                 ,self.nombres
                                 ,self.primer_apellido
                                 ,self.segundo_apellido
                                 , self.email
                                 , self.contraseña
                                 , self.tipo_usuario):
                
                self.inicializar_valores_por_defecto
                return rx.redirect("/login")
            
            else:
                self.error = True

    # Autenticar un usuario
    def autenticar(self):
        usuario = autenticar_usuario(self.email, self.contraseña)
        #self.inicializar_valores_por_defecto
        if usuario:
            self.inicializar_valores_por_defecto
            print(self.contraseña,"   AUTENTICADO........",self.email, self.contraseña)
            #return rx.redirect(f"/dashboard/{usuario.tipo_usuario}")
            return rx.redirect("https://reflex.dev/")
        else:
            self.error = True