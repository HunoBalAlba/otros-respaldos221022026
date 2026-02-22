import reflex as rx

from typing import List, Dict
import numpy as np

class CheckboxState(rx.State):
    checked_1_1: bool = False
    checked_1_2: bool = False
    checked_1_3: bool = True
    checked_1_4: bool = False
    checked_1_5: bool = False
    checked_1_6: bool = False

    checked_2_1: bool = False
    checked_2_2: bool = False
    checked_2_3: bool = False
    checked_2_4: bool = False
    checked_2_5: bool = False
    checked_2_6: bool = False

    checked_3_1: bool = False
    checked_3_2: bool = False
    checked_3_3: bool = True
    checked_3_4: bool = False
    checked_3_5: bool = False
    checked_3_6: bool = False

    A = [[False, True, False,False, False, False],
           [False,False,True,False, False, False], 
           [False,True,False,True, False, False]]
    B=[True,True,False,False]
    C={11:True,12:False,13:True,14:False,15:True,16:False
       ,21:False,22:True,23:False,24:True,25:True,26:False
       ,31:False,32:True,33:False,34:False,35:True,36:True}
    
    valores_bool: Dict[int, bool] = {
        11: False,
        12: True,
        13: False,
        14: False,
        15: True,
        16: False,
        21: False,
        22: True,
        23: False,
        24: False,
        25: True,
        26: False,
    }
    
    def cambiar_valor_dic(self,x:int,y:int,valor:bool):
        self.color_chart[x*10+y]=valor

def checkbox_example():
    return rx.vstack(
        #rx.heading(CheckboxState.checked),
        rx.checkbox(on_change=CheckboxState.set_checked_1_1),
    )