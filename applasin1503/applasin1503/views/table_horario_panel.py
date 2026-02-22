import reflex as rx
from ..backend.backend import State, Player
from ..backend.data_items import teams_dict, position_dict
from ..components.item_badges import item_badge

from typing import List, Dict
import random
import numpy as np

from ..backend.data_items_horario import horas_33,matriz_cod_celda_horario_22,matiz_horario,paquetes_con_inscritos,paquetes_con_horario_laboratorio,paquetes_con_horario,paquetes_con_horario_color,lista_colores
chip_props = {
    #"radius": "full",
    "radius": "large",
    "variant": "surface",
    "size": "3",
    "cursor": "pointer",
    "style": {"_hover": {"opacity": 0.75}},
}
class HorarioBasicChipsState(rx.State):
    selected_items: list[str] = []#matriz_cod_celda_horario[0][:0]
    #cursos_horario:Dict[str, List]=(cursos_com_horario)
    lista_aux:list[str]=[]

    horas:list[str]=horas_33
    matriz_cod_celda_horario:list[list[str]]=matriz_cod_celda_horario_22

    matriz_hora_dia:Dict[str,List]=(matiz_horario)

    paquete_horario_iscritos_dic:Dict[str,str]=(paquetes_con_inscritos)
    paquete_horario_laboratorio_dic:Dict[str,str]=(paquetes_con_horario_laboratorio)
    
    paquete_horario_dict:Dict[str,List]=(paquetes_con_horario)
    paquete_horario_color_dict:Dict[str,str]=(paquetes_con_horario_color)

    value_laboratorio: str = "Lasin I"
    value_paquete_istructor: str = "Python I - Lic. Juan Gabriel Rios - A"

    
    def obtener_nombre_paquete(self,a:str):
        lista_a=a.split("-")
        return lista_a[0]
    def obtener_nombre_laboratorio(self,a:str):
        lista_a=a.split("-")
        return lista_a[1]
    def si_existe_item_en_lista(self, llave:str,item:str):
        return self.paquete_horario_dict[llave].contains(item)
    def change_value_laboratorio(self, value: str):
        """Change the select value var."""
        self.selected_items.clear()
        self.value_laboratorio = value

    def change_value_paquete_istructor(self, value: str):
        """Change the select value var."""
        self.selected_items.clear()
        self.value_paquete_istructor = value

    def add_selected(self, item: str):
        
        llave_dic=f"{self.value_paquete_istructor}"
        for a in self.paquete_horario_dict.keys():
            if a == llave_dic:
                if item in self.paquete_horario_dict[a]:
                    return
            
        self.selected_items.append(item)

    def remove_selected(self, item: str):
        self.selected_items.remove(item)

    def clear_selected(self):
        self.selected_items.clear()

    def quitar_paquet_horario(self, llave_cad:str):
        self.paquete_horario_dict.pop(llave_cad)
        self.paquete_horario_color_dict.pop(llave_cad)

    def verificar_en_el_horario(self,item:str):
        
        return item
    def guradar_horario(self):
        llave_dic=f"{self.value_paquete_istructor}"
        print("llave dic : ",llave_dic)
        lista_cod=[]
        for a in self.selected_items:
            lista_cod.append(a)
        
        self.paquete_horario_laboratorio_dic.update({llave_dic:self.value_laboratorio})
        self.paquete_horario_dict.update({llave_dic:lista_cod})
        self.paquete_horario_color_dict.update({llave_dic:np.random.choice(lista_colores)})
        self.paquete_horario_iscritos_dic.update({llave_dic:"0"})
        self.selected_items.clear()
    


# def selected_item_chip(item: str) -> rx.Component:
#     #numero=int(item)
#     #list_item=item.split("")
#     list_cod=HorarioBasicChipsState.matriz_hora_dia[item]
#     #nn_hh=int(str(dig_hora))
#     #hora=horas[int(str(list_item[0]))]
#     #dig_dia_semana=list_item[-1]
#     return rx.badge(
#         #item,
#         rx.box(
#                     rx.heading(f"{list_cod[1]}",size='2'),
#                     rx.text(
#                         f"{list_cod[0]}",size='1'
#                     ),
#                 ),
#         #f"Hora: {list_cod[0]} Dia:{list_cod[1]} ",
#         #f"Hora: {list_cod[0]} Dia:{list_cod[1]}  valor_matiz:{(list_cod)}   item:{item}",
#         rx.icon("circle-x", size=18),
#         color_scheme="green",
#         **chip_props,
#         on_click=HorarioBasicChipsState.remove_selected(item),
#     )

# def _badge(text: str, color_scheme: LiteralAccentColor) -> rx.Component:
#     return rx.badge(
#         text, color_scheme=color_scheme, radius="large", variant="surface", size="3"
#     )
def card_paquete_de_horario(llave:str)->rx.Component:
    paquete=llave.split("-")[0]
    instructor=llave.split("-")[1]
    paralelo=llave.split("-")[2]
    laboratorio=HorarioBasicChipsState.paquete_horario_laboratorio_dic[llave]
    inscritos=HorarioBasicChipsState.paquete_horario_iscritos_dic[llave]
    return rx.badge(
            rx.box(
                rx.hstack(
                    rx.avatar(fallback=f"{inscritos}", radius="full"),
                    rx.box(
                        rx.heading(paquete,size='1'),
                        rx.text(instructor,size='1'),
                        rx.text(f"{paralelo} - {laboratorio}",size='1'),
                    ),
                    align="center"
                ),
                

            ),
            #f"{paquete}  {laboratorio}",
            color_scheme=HorarioBasicChipsState.paquete_horario_color_dict[llave]
    ),
def separar_text_paquete_instructor(cad:str)->rx.Component:
    paquete=cad.split("-")[0]
    instructor=cad.split("-")[1]
    return rx.box(
        rx.text(paquete,size='1'),
        rx.text(instructor,size='1')
    )
def unselected_item_chip(item: str) -> rx.Component:
    
    return rx.flex(
        rx.cond(
            False,###### cambiar si se trata de un usuario
            rx.vstack(
                rx.cond(
                    HorarioBasicChipsState.selected_items.contains(item),
                    #rx.fragment(),
                    rx.badge(
                        rx.box(
                            rx.heading(f"{HorarioBasicChipsState.value_laboratorio}",size='3'),
                            separar_text_paquete_instructor(HorarioBasicChipsState.value_paquete_istructor),
                        ),
                        
                        rx.icon("circle-x", size=18),
                        color_scheme="green",
                        #**chip_props,
                        
                        on_click=HorarioBasicChipsState.remove_selected(item),
                        radius="large",
                    ),
                    rx.badge(
                        "",
                        #item,
                        rx.icon("circle-plus", size=18),
                        color_scheme="gray",
                        #**chip_props,
                        on_click=HorarioBasicChipsState.add_selected(item),
                    ),
                ),
                
                rx.divider(),
            ),
        ),
        
        # Unselected Items
        rx.vstack(
            rx.foreach(
                HorarioBasicChipsState.paquete_horario_dict.keys(),
                lambda llave:
                rx.cond(
                        HorarioBasicChipsState.paquete_horario_dict[llave].contains(item),
                        rx.box(
                            card_paquete_de_horario(llave),
                        ),
                        
                        rx.fragment(),
                    ),
                
            ),
            
            
        ),
        spacing="1",
        direction="column",
    )


###########################################################################################################################


def boton_guardar_asignacion_horario()->rx.Component:
    return rx.button(
        "Guardar Horario",
        on_click=HorarioBasicChipsState.guradar_horario(),
    )
def boton_quitar_paquete_del_horario():
    return rx.alert_dialog.root(
    rx.alert_dialog.trigger(
        rx.button("Revoke access", color_scheme="red"),
    ),
    rx.alert_dialog.content(
        rx.alert_dialog.title("Revoke access"),
        rx.alert_dialog.description(
            "Are you sure? This application will no longer be accessible and any existing sessions will be expired.",
            size="2",
        ),
        rx.flex(
            rx.alert_dialog.cancel(
                rx.button(
                    "Cancel",
                    variant="soft",
                    color_scheme="gray",
                ),
            ),
            rx.alert_dialog.action(
                rx.button(
                    "Revoke access",
                    color_scheme="red",
                    variant="solid",
                ),
            ),
            spacing="3",
            margin_top="16px",
            justify="end",
        ),
        style={"max_width": 450},
    ),
)


def _header_cell(text: str, icon: str) -> rx.Component:
    return rx.table.column_header_cell(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(text),
            align="center",
            spacing="2",
        ),
    )


def _show_player(horass: str, index: int) -> rx.Component:
    bg_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 1),
        rx.color("accent", 2),
    )
    hover_color = rx.cond(
        index % 2 == 0,
        rx.color("gray", 3),
        rx.color("accent", 3),
    )
    return rx.table.row(
        rx.table.row_header_cell(horass),
        rx.foreach(
            HorarioBasicChipsState.matriz_cod_celda_horario[index],
            
            lambda x: rx.table.cell(unselected_item_chip(x)),
        ),
       
        style={"_hover": {"bg": hover_color}, "bg": bg_color},
        align="center",
    )



def main_table_panel() -> rx.Component:
    return rx.fragment(
        
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    _header_cell("Hora", "square-user-round"),
                    _header_cell("Lunes", "shield-half"),
                    _header_cell("Martes", "hash"),
                    _header_cell("Miercoles", "person-standing"),
                    _header_cell("Jueves", "user"),
                    _header_cell("viernes", "ruler"),
                    _header_cell("Sábado", "weight"),
                    # _header_cell("College", "graduation-cap"),
                    # _header_cell("Salary", "dollar-sign"),
                ),
            ),
            rx.table.body(
                rx.foreach(
                    HorarioBasicChipsState.horas,
                    lambda x, index: _show_player(x, index),
                )
            ),
            variant="surface",
            size="3",
            width="100%",
        ),
        #_pagination_view(),
    )
