import reflex as rx
from servicios.servicio_estudiante import crear_estudiante
from base_de_datos import obtener_sesion

class EstadoEstudiante(rx.State):
    """
    Estado reactivo para manejar los datos del formulario de estudiantes.
    """
    nombre: str = ""
    correo: str = ""
    telefono: str = ""

    def manejar_envio(self):
        """
        Maneja el envío del formulario para crear un nuevo estudiante.
        """
        with obtener_sesion() as sesion:
            crear_estudiante(sesion, self.nombre, self.correo, self.telefono)
            self.nombre = ""
            self.correo = ""
            self.telefono = ""

def formulario_estudiante():
    """
    Renderiza el formulario para crear un nuevo estudiante.
    """
    return rx.vstack(
        rx.input(placeholder="Nombre", on_change=EstadoEstudiante.set_nombre),
        rx.input(placeholder="Correo", on_change=EstadoEstudiante.set_correo),
        rx.input(placeholder="Teléfono", on_change=EstadoEstudiante.set_telefono),
        rx.button("Guardar", on_click=EstadoEstudiante.manejar_envio),
    )

@rx.page()
def pagina_estudiantes():
    """
    Renderiza la página de gestión de estudiantes.
    """
    return rx.container(
        rx.heading("Gestión de Estudiantes"),
        formulario_estudiante(),
    )