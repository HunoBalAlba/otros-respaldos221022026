
import reflex as rx
#from ..views.tabla_usuarios import main_table
from ..views.tabla_usuarios import main_table




def accordion_por_tipos_de_usuarios(tipo_u:str)->rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=tipo_u,
            content=rx.vstack(
                #panel_de_cursos_del_mes(),
                main_table(),
            ),
        ),
        
        collapsible=True,
        width="100%",
        type="multiple",
        variant="ghost",
    )

def mostrar_todos_los_usuarios_por_tipo():
    return rx.vstack(
        accordion_por_tipos_de_usuarios("Estudiantes"),
        accordion_por_tipos_de_usuarios("Docentes"),
        accordion_por_tipos_de_usuarios("Administradores"),
        
    )
