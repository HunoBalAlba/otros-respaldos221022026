import reflex as rx
from typing import Any




class DataEditorState_HP(rx.State):
    clicked_data: str = "Cell clicked: "

    cols: list[Any] = [
        "hora","lunes","martes"
    ]

    data = [
        "08 - 09", "PYTHON 1 LASIN I",
    ]

    def click_cell(self, pos):
        col, row = pos
        yield self.get_clicked_data(pos)

    def get_clicked_data(self, pos) -> str:
        self.clicked_data = f"Cell clicked: {pos}"


