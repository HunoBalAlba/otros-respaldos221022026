import reflex as rx
from ...views.tabla_laboratorio import main_table_laboratrorio
from ...views.tabla_ubicaciones_gps import main_table_ubicaciones
from ...views.tabla_costo_de_curso import main_table_costos
from ...views.tabla_institucion import main_table_Institucion
from ...views.tabla_multimedia_archivo import main_table_Archivos
from ...views.tabla_paquete import main_table_paquete_prurba #main_table_paquete_prurba

#from ...views.table import main_table_Archivos_prueba

from ...backend.backend_multimedia_archivos import MultimediaArchivoState
from ...backend.backend_costo_del_curso import CostoState
from ...backend.backend_laboratorio import LaboratorioState
from ...backend.backend_ubicaciones_gps import UbicacionGpsState
from ...backend.backend_institucion import InstitucionState
from ...backend.backend_paquete import PaqueteState

class SegmentedStateMasOpciones(rx.State):
    control: str = "paquetes"


def vista_mas_opciones_administrador() -> rx.Component:
    return rx.vstack(
            rx.scroll_area(
                rx.segmented_control.root(
                    rx.segmented_control.item("Paquetes", value="paquetes",on_click=PaqueteState.load_entries),
                    rx.segmented_control.item("Costos de curso", value="costo_c",on_click=CostoState.load_entries),
                    rx.segmented_control.item("Laboratorios", value="laboratorios",on_click=LaboratorioState.load_entries),
                    rx.segmented_control.item("Ubicaciones GPS", value="ubicaciones",on_click=UbicacionGpsState.load_entries),
                    rx.segmented_control.item("Instituciones", value="instituciones",on_click=InstitucionState.load_entries),
                    rx.segmented_control.item("Multimedia", value="archivos",on_click=MultimediaArchivoState.load_entries),
                    on_change=SegmentedStateMasOpciones.setvar("control"),
                    value=SegmentedStateMasOpciones.control,
                ),
                scrollbars="horizontal",
            ),
            rx.cond(
                SegmentedStateMasOpciones.control == "paquetes",
                rx.card(
                    vista_mas_opciones_administrador_paquete(),
                    width="100%",
                ),
                rx.cond(
                    SegmentedStateMasOpciones.control == "costo_c",
                    rx.card(
                        vista_mas_opciones_administrador_costos_curso(),
                        width="100%",
                    ),
                    rx.cond(
                        SegmentedStateMasOpciones.control == "laboratorios",
                        rx.card(
                            vista_mas_opciones_administrador_laboratorios(),
                            width="100%",
                        ),
                        rx.cond(
                            SegmentedStateMasOpciones.control == "ubicaciones",
                            rx.card(
                                vista_mas_opciones_administrador_ubicaciones_gps(),
                                width="100%",
                            ),
                            rx.cond(
                                SegmentedStateMasOpciones.control == "instituciones",
                                rx.card(
                                    vista_mas_opciones_administrador_instituciones(),
                                    width="100%",
                                ),
                                rx.cond(
                                    SegmentedStateMasOpciones.control == "archivos",
                                    rx.card(
                                        vista_mas_opciones_administrador_archivos(),
                                        width="100%",
                                    ),
                                    rx.text("Selecciona una opción.")
                                ),
                            ),
                        ),
                        
                        
                    )
                )
            )
        ),


def vista_mas_opciones_administrador_paquete() -> rx.Component:
    return rx.vstack(
        #rx.text("vista_mas_opciones_administrador_paquete"),
        main_table_paquete_prurba()
        #main_table_Archivos_prueba()
    )
def vista_mas_opciones_administrador_costos_curso() -> rx.Component:
    return rx.vstack(
        #rx.text("vista_mas_opciones_administrador_costos_curso"),
        main_table_costos()
    )
def vista_mas_opciones_administrador_laboratorios() -> rx.Component:
    return rx.vstack(
        #rx.text("vista_mas_opciones_administrador_laboratorios"),
        main_table_laboratrorio()
        #rx.box(main_table(), width=["100%", "100%", "100%", "60%"]),
    )
def vista_mas_opciones_administrador_ubicaciones_gps() -> rx.Component:
    return rx.vstack(
        #rx.text("vista_mas_opciones_administrador_ubicaciones_gps"),
        main_table_ubicaciones()
        #rx.box(main_table(), width=["100%", "100%", "100%", "60%"]),
    )
def vista_mas_opciones_administrador_instituciones() -> rx.Component:
    return rx.vstack(
        #rx.text("vista_mas_opciones_administrador_instituciones"),
        main_table_Institucion(),
        #main_table_ubicaciones()
        #rx.box(main_table(), width=["100%", "100%", "100%", "60%"]),
    )

def vista_mas_opciones_administrador_archivos() -> rx.Component:
    return rx.vstack(
        #rx.text("vista_mas_opciones_administrador_instituciones"),
        main_table_Archivos(),
        #main_table_ubicaciones()
        #rx.box(main_table(), width=["100%", "100%", "100%", "60%"]),
    )
#