"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config

from .pages.index_a import index_a

from .pages.index_e import index_e

from .pages.index_i import index_i

from .components.subir_video import index_video
from .views.navbar import navbar
from .components.mensajes.mensaje_bienvenida import mensaje_bienvinida
from .components.lista_cursos import mostrar_cursos_actuales

from .backend.backend_laboratorio import LaboratorioState
from .backend.backend_ubicaciones_gps import UbicacionGpsState
from .backend.backend_costo_del_curso import CostoState
from .backend.backend_institucion import InstitucionState

#from .components.subir_archivos import SubirArchivosState


def index() -> rx.Component:
    return rx.vstack(
        navbar(),
        rx.flex(
            rx.box(mensaje_bienvinida(), width=["100%", "100%", "100%", "30%"]),
            rx.box(mostrar_cursos_actuales(), width=["100%", "100%", "100%", "70%"]),
                        
            spacing="6",
            width="100%",
            flex_direction=["column", "column", "column", "row"],
        ),
        #height="100vh",
        bg=rx.color("accent", 1),
        width="100%",
        spacing="6",
        padding_x=["1.5em", "1.5em", "3em"],
        padding_y=["1em", "1em", "2em"],
    )




app = rx.App()
app.add_page(index,route="/")
app.add_page(index_video,route="/video")

app.add_page(index_a,route="/index_a")

# app.add_page(index_a,route="/index_a", on_load=[LaboratorioState.load_entries
#                                                 ,UbicacionGpsState.load_entries
#                                                 ,CostoState.load_entries
#                                                 ,InstitucionState.load_entries
#                                                 #,SubirArchivosState.cargar_imagenes
#                                                 ])

app.add_page(index_e,route="/index_e")

app.add_page(index_i,route="/index_i")

