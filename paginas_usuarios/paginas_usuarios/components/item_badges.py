# from typing import Dict, List

# import reflex as rx
# from reflex.components.radix.themes.base import (
#     LiteralAccentColor,
# )

# from .subir_archivos import SubirArchivosState


# # def _get_item_color(
# #     item: str, 
# #     items_dict: Dict[str, LiteralAccentColor]
# # ) -> rx.Component:
# #     return rx.match(item, *[(t, items_dict.get(t, "blue")) for t in items_dict], "blue")


# badge_props = {
#     "radius": "full",
#     "variant": "surface",
#     "size": "3",
#     "margin": "5px",
#     "cursor": "pointer",
#     "style": {"_hover": {"opacity": 0.75}},
# }

# # rx.grid(
# #             rx.foreach(
# #                 SubirArchivosState.img,
# #                 lambda img: rx.vstack(
# #                     rx.image(src=rx.get_upload_url(img)),
# #                     rx.text(img),
# #                 ),
# #             ),
# #             columns="2",
# #             spacing="1",
# #         ),
# def _selected_item_badge(
#     item_name: str
# ) -> rx.Component:
#     return rx.badge(
#         rx.image(src=rx.get_upload_url(item_name),width="100px",height="100px"),
#         item_name,
#         rx.icon("x", size=18),
#         color_scheme="green",
#         **badge_props,
#         on_click=lambda: SubirArchivosState.remove_selected(item_name),
#     )


# def _unselected_item_badge(
#     item_name: str
# ) -> rx.Component:
#     return rx.cond(
#         SubirArchivosState.no_selectedo_items.contains(item_name),
#         rx.badge(
#             rx.image(src=rx.get_upload_url(item_name),width="100px",height="100px"),
#             item_name,
#             rx.icon("plus", size=18),
#             color_scheme="tomato",
#             **badge_props,
#             on_click=lambda: SubirArchivosState.add_selected(item_name),
#         ),
#     )


# # def _badge(text: str, color_scheme: LiteralAccentColor) -> rx.Component:
# #     return rx.badge(
# #         text, color_scheme=color_scheme, radius="large", variant="surface", size="3"
# #     )


# # def item_badge(item: str, item_dict: Dict[str, LiteralAccentColor]) -> rx.Component:
# #     return rx.match(
# #         item,
# #         *[(t, _badge(t, item_dict.get(t, "blue"))) for t in item_dict],
# #         _badge("item", "blue"),
# #     )
