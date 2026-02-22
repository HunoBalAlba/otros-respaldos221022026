# import reflex as rx

# from ..backend.backend_paqute import Paquete,PaqueteState
# from ..components.form_field import form_field,form_field_variables_con_estados
# from ..components.gender_badges import gender_badge


# def _header_cell(text: str, icon: str):
#     return rx.table.column_header_cell(
#         rx.hstack(
#             rx.icon(icon, size=18),
#             rx.text(text),
#             align="center",
#             spacing="2",
#         ),
#     )

# def _show_paquetes(paquete_: Paquete):
#     """Show a Laboratorio in a table row."""
#     #fecha_hora=paquete_.fecha_hora_registro.strftime("%Y-%m-%d %H:%M:%S")
#     return rx.table.row(
#         rx.table.row_header_cell(paquete_.titulo),
#         rx.table.cell(paquete_.nivel),
#         rx.table.cell(paquete_.descripcion),
#         #rx.table.cell(paquete_.descripcion),
#         # rx.table.cell(
#         #     rx.match(
#         #         user.gender,
#         #         ("Male", gender_badge("Male")),
#         #         ("Female", gender_badge("Female")),
#         #         ("Other", gender_badge("Other")),
#         #         gender_badge("Other"),
#         #     )
#         # ),
#         # rx.table.cell(user.location),
#         # rx.table.cell(user.job),
#         # rx.table.cell(user.salary),
#         rx.table.cell(
#             rx.hstack(
#                 # rx.cond(
#                 #     (LaboratorioState.current_user.id == user.id),
#                 #     rx.button(
#                 #         rx.icon("mail-plus", size=22),
#                 #         rx.text("Generate Email", size="3"),
#                 #         color_scheme="blue",
#                 #         on_click=LaboratorioState.generate_email(user),
#                 #         loading=LaboratorioState.gen_response,
#                 #     ),
#                 #     rx.button(
#                 #         rx.icon("mail-plus", size=22),
#                 #         rx.text("Generate Email", size="3"),
#                 #         color_scheme="blue",
#                 #         on_click=LaboratorioState.generate_email(user),
#                 #         disabled=LaboratorioState.gen_response,
#                 #     ),
#                 # ),
#                 _update_paquete__dialog(paquete_),
#                 rx.cond(
#                     True,#paquete_.esta_usado==False,
#                     rx.fragment(
#                         _delete_paquete__dialog(paquete_),
#                     ),
#                     #rx.text("gato")
                    
#                 ),
                
#                 # rx.icon_button(
#                 #     rx.icon("trash-2", size=22),
#                 #     on_click=lambda: LaboratorioState.delete_customer(user.id),
#                 #     size="2",
#                 #     variant="solid",
#                 #     color_scheme="red",
#                 # ),
#                 min_width="max-content",
#             )
#         ),
#         style={"_hover": {"bg": rx.color("accent", 2)}},
#         align="center",
#     )


# def _add_paquete_button() -> rx.Component:
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.button(
#                 rx.icon("plus", size=26),
#                 rx.text("Agregar Paquete ", size="4", display=["none", "none", "block"]),
#                 size="3",
#             ),
#         ),
#         rx.dialog.content(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="boxes", size=34),
#                     color_scheme="blue",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.dialog.title(
#                         "Paquetees Onboarding",
#                         weight="bold",
#                         margin="0",
#                     ),
#                     rx.dialog.description(
#                         "Fill the form with the Paquetees info",
#                     ),
#                     spacing="1",
#                     height="100%",
#                     align_items="start",
#                 ),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.flex(
#                     rx.flex(
#                         rx.hstack(
#                             # Name
#                             form_field_variables_con_estados(
#                                 "Título",
#                                 "Python I",
#                                 "text",
#                                 "titulo",
#                                 "box",
#                                 PaqueteState.set_titulo
#                             ),
#                             # Location
#                             rx.vstack(
#                                 rx.hstack(
#                                     rx.icon("blocks", size=16, stroke_width=1.5),
#                                     rx.text("Nivel de paquete"),
#                                     align="center",
#                                     spacing="2",
#                                 ),
#                                 rx.select(
#                                     PaqueteState.LISTA_NIVELES,
#                                     placeholder="Seleccione Nivel",
#                                     width="100%",
#                                     value=PaqueteState.nivel,
#                                     on_change=PaqueteState.set_nivel
                                
#                                 ),
#                                 width="100%",
#                             ),
#                             flex_direction=[
#                                 "column",
#                                 "row",
#                                 "row",
#                             ],
#                             spacing="3",
#                             width="100%",
#                         ),
#                         rx.vstack(
                           
#                             form_field_variables_con_estados(
#                                 "Descripcion del paquete",
#                                 "Opcional",
#                                 "text", 
#                                 "descripcion",
#                                 "book-type",
#                                 PaqueteState.set_descripcion
#                             ),
#                             #spacing="3",
#                             width="100%",
#                         ),
                        

#                         width="100%",
#                         direction="column",
#                         spacing="3",
#                     ),
               
#                     rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "Cancel",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         #rx.form.submit(
#                         rx.dialog.close(
#                                 rx.button("Agregar Paquete "),
#                                 on_click=PaqueteState.add_paquete_to_db
#                             ),
#                             #as_child=True,
#                         #),
#                         padding_top="2em",
#                         spacing="3",
#                         mt="4",
#                         justify="end",
#                     ),
                   
#                 width="100%",
#                 direction="column",
#                 spacing="4",
#             ),
#             width="100%",
#             max_width="450px",
#             justify=["end", "end", "start"],
#             padding="1.5em",
#             border=f"2.5px solid {rx.color('accent', 7)}",
#             border_radius="25px",
#         ),
#     )


# def _update_paquete__dialog(paquete_):
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.icon_button(
#                 rx.icon("square-pen", size=22),
#                 color_scheme="green",
#                 size="2",
#                 variant="outline",
#                 on_click=lambda: PaqueteState.get_paquete(paquete_),
#             ),
#         ),
#         rx.dialog.content(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="blocks", size=34),
#                     color_scheme="blue",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.dialog.title(
#                         "Editar Paquete",
#                         weight="bold",
#                         margin="0",
#                     ),
#                     rx.dialog.description(
#                         "Editar Paquete info",
#                     ),
#                     spacing="1",
#                     height="100%",
#                     align_items="start",
#                 ),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.flex(
#                 rx.form.root(
#                     # rx.flex(
#                     #     rx.hstack(
#                     #         # Name
#                     #         form_field(
#                     #             "Título",
#                     #             "Nombre del Paquete",
#                     #             "text",
#                     #             "titulo",
#                     #             "blocks",
#                     #             paquete_.titulo
#                     #         ),
#                     #         # Location
#                     #         form_field(
#                     #             "Nivel",
#                     #             "Nivel de Paquete",
#                     #             "text",
#                     #             "nivel",
#                     #             "blocks",
#                     #             paquete_.nivel
#                     #         ),
#                     #         flex_direction=[
#                     #             "column",
#                     #             "row",
#                     #             "row",
#                     #         ],
#                     #         spacing="3",
#                     #         width="100%",
#                     #     ),
                        
#                     #     rx.hstack(
#                     #         # # Name
#                     #         # form_field(
#                     #         #     "Correo electronico",
#                     #         #     "coreo@gmail.com",
#                     #         #     "mail",
#                     #         #     "correo",
#                     #         #     "user",
#                     #         #     paquete_.correo
#                     #         # ),
#                     #         # Location
#                     #         form_field(
#                     #             "Descripcion",
#                     #             "Describir el paquete",
#                     #             "text",
#                     #             "descripcion",
#                     #             "brush",
#                     #             paquete_.descripcion
#                     #         ),
#                     #         flex_direction=[
#                     #             "column",
#                     #             "row",
#                     #             "row",
#                     #         ],
#                     #         spacing="3",
#                     #         width="100%",
#                     #     ),
#                     #     # rx.hstack(
                            
#                     #     #     form_field(
#                     #     #         "Detalle", "detalle", "text", "detalle", "briefcase",
#                     #     #         paquete_.detalle
#                     #     #     ),
#                     #     #     spacing="3",
#                     #     #     width="100%",
#                     #     # ),
                       
#                     #     direction="column",
#                     #     spacing="3",
#                     # ),
#                     rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "Cancel",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         rx.form.submit(
#                             rx.dialog.close(
#                                 rx.button("Actualizar paquete"),
#                             ),
#                             as_child=True,
#                         ),
#                         padding_top="2em",
#                         spacing="3",
#                         mt="4",
#                         justify="end",
#                     ),
#                     on_submit=PaqueteState.update_paquete_to_db,
#                     reset_on_submit=False,
#                 ),
#                 width="100%",
#                 direction="column",
#                 spacing="4",
#             ),
#             max_width="450px",
#             padding="1.5em",
#             border=f"2px solid {rx.color('accent', 7)}",
#             border_radius="25px",
#         ),
#     )

# ######################################

# def _delete_paquete__dialog(paquete_):
#     return rx.dialog.root(
#         rx.dialog.trigger(
#             rx.icon_button(
#                 rx.icon("trash-2", size=22),
#                 color_scheme="red",
#                 size="2",
#                 variant="outline",
#                 #on_click=lambda: LaboratorioState.get_laboratorio(laboratorio),
#             ),
#         ),
#         rx.dialog.content(
#             rx.hstack(
#                 rx.badge(
#                     rx.icon(tag="trash", size=34),
#                     color_scheme="blue",
#                     radius="full",
#                     padding="0.65rem",
#                 ),
#                 rx.vstack(
#                     rx.dialog.title(
#                         "Eliminar Paquete",
#                         weight="bold",
#                         margin="0",
#                     ),
#                     rx.dialog.description(
#                         "Eliminar Paquete info",
#                     ),
#                     spacing="1",
#                     height="100%",
#                     align_items="start",
                    
#                 ),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.vstack(
#                 card_ver_Paquete(paquete_),
#                 height="100%",
#                 spacing="4",
#                 margin_bottom="1.5em",
#                 align_items="center",
#                 width="100%",
#             ),
#             rx.flex(
#                         rx.dialog.close(
#                             rx.button(
#                                 "Cancel",
#                                 variant="soft",
#                                 color_scheme="gray",
#                             ),
#                         ),
#                         rx.form.submit(
#                             rx.dialog.close(
#                                 rx.button("Eliminar Paquete",on_click=PaqueteState.delete_paquete(paquete_)),
#                             ),
#                             as_child=True,
#                         ),
#                         padding_top="2em",
#                         spacing="3",
#                         mt="4",
#                         justify="end",
#                     ),
#             max_width="450px",
#             padding="1.5em",
#             border=f"2px solid {rx.color('accent', 7)}",
#             border_radius="25px",
#         ),
#     )

# def main_table_paquete():
#     return rx.fragment(
#         rx.flex(
#             _add_paquete_button(),
#             rx.spacer(),
#             rx.cond(
#                 PaqueteState.sort_reverse,
#                 rx.icon(
#                     "arrow-down-z-a",
#                     size=28,
#                     stroke_width=1.5,
#                     cursor="pointer",
#                     on_click=PaqueteState.toggle_sort,
#                 ),
#                 rx.icon(
#                     "arrow-down-a-z",
#                     size=28,
#                     stroke_width=1.5,
#                     cursor="pointer",
#                     on_click=PaqueteState.toggle_sort,
#                 ),
#             ),
#             rx.select(
#                 [
#                     "titulo",
#                     "nivel",
#                     "descripcion",
#                 ],
#                 placeholder="Ordenar por: Título Paquete",
#                 size="3",
#                 on_change=lambda sort_value: PaqueteState.sort_values(sort_value),
#             ),
#             rx.input(
#                 rx.input.slot(rx.icon("search")),
#                 placeholder="Buscar...",
#                 size="3",
#                 max_width="225px",
#                 width="100%",
#                 variant="surface",
#                 on_change=lambda value: PaqueteState.filter_values(value),
#             ),
#             justify="end",
#             align="center",
#             spacing="3",
#             wrap="wrap",
#             width="100%",
#             padding_bottom="1em",
#         ),
#         rx.table.root(
#             rx.table.header(
#                 rx.table.row(
#                     _header_cell("Título", "square-user-round"),
#                     _header_cell("Nivel", "mail"),
#                     #_header_cell("fecha_hora_registro", "person-standing"),
#                     _header_cell("Descripción", "user-round"),
#                     # _header_cell("Location", "map-pinned"),
#                     # _header_cell("Job", "briefcase"),
#                     # _header_cell("Salary", "dollar-sign"),
#                     _header_cell("Acciones", "cog"),
#                 ),
#             ),
#             rx.table.body(rx.foreach(PaqueteState.paquetees, _show_paquetes)),
#             variant="surface",
#             size="3",
#             width="100%",
#         ),
#     )
# ##################################################
# def card_ver_Paquete(paquete_):
#     return rx.card(
#         rx.data_list.root(
#             rx.data_list.item(
#                 rx.data_list.label("Nivel del Paquete"),
#                 rx.data_list.value(
#                     rx.badge(
#                         f"{paquete_.nivel}",
#                         variant="soft",
#                         radius="full",
#                     )
#                 ),
#                 align="center",
#             ),
#             rx.data_list.item(
#                 rx.data_list.label("Título del Paquete"),
#                 rx.data_list.value(f"{paquete_.titulo}"),
#             ),

#             rx.data_list.item(
#                 rx.data_list.label("Descripción"),
#                 rx.data_list.value(f"{paquete_.descripcion}"),
#                 align="center",
#             ),
            
            
#         ),
#     ),