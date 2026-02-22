import reflex as rx
from .card_lista_cursos_por_mes import  mostrar_todos_los_cursos_por_mes

def contenedor_lista_de_cursos()->rx.Component:
    return mostrar_todos_los_cursos_por_mes()