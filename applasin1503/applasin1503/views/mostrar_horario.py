from typing import List, Dict
import reflex as rx

class ComplexDictForeachState(rx.State):
    color_chart: Dict[int, bool] = {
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

