# import reflex as rx
# from typing import Dict, List
# from ..backend.backend_multimedia_archivos import MultimediaArchivoState

# # class MultimediaArchivoState(rx.State):
# #     """The app state."""
# #     img: list[str]
# #     videos:list[str]
# #     pdf_s:list[str]
# #     otros_archivos:list[str]
# #     selected_items: list[str] = []
# #     no_selectedo_items: list[str] = []
    

# #     def add_selected(self,  item: str):
# #         self.selected_items.append(self.no_selectedo_items.remove(item))

# #     def remove_selected(self,  item: str):
# #         self.no_selectedo_items.append(self.selected_items.remove(item))

# #     def add_all_selected(self):
# #         #self.cargar_imagenes
# #         self.no_selectedo_items.clear()
# #         self.selected_items=self.img

# #     def clear_selected(self):
# #         #self.cargar_imagenes
# #         self.selected_items.clear()
# #         self.no_selectedo_items=self.img

# #     # def random_selected(self):
# #     #     self.selected_items = np.random.choice(
# #     #         all_items[list_name],
# #     #         size=np.random.randint(1, len(all_items[list_name]) + 1),
# #     #         replace=False,
# #     #     ).tolist()
# #     # The images to show.
# #     #
# #     # @rx.event
# #     # async def cargar_imagenes(self):
# #     #     #files: list[rx.UploadFile]
# #     #     files=rx.upload_files(upload_id="upload2")
# #     #     for file in files:
# #     #         upload_data = await file.read()
# #     #         outfile = rx.get_upload_dir() / file.name#filename

# #     #         # Save the file.
# #     #         with outfile.open("wb") as file_object:
# #     #             file_object.write(upload_data)

# #     #         # print("------------------------------------------------  deaders       -------------")
# #     #         # print(file.headers)
            
# #     #         lista_separar_nombre=file.name.split(".")
# #     #         print(f" lista_separar_nombre::: {lista_separar_nombre}")
# #     #         if lista_separar_nombre[2]=="png" or lista_separar_nombre[2]=="jpg" or lista_separar_nombre[2]=="gif" or lista_separar_nombre[2]=="webp":
# #     #         # Update the img var.
# #     #             self.img.append(file.name)
# #     #         elif lista_separar_nombre[2]=="mp4" :
# #     #             self.videos.append(file.name)
# #     #         elif lista_separar_nombre[2]=="pdf" :
# #     #             self.pdf_s.append(file.name)
# #     #         else:
# #     #             self.otros_archivos.append(file.name)
# #     #         print("---------------------                ARCHIVOS                      -------------")
# #     #         print(file.name)
# #     #         print(file.size)
# #     #         print(str(file))
# #     #     self.no_selectedo_items=self.img

# #     #     #async with self:
# #     #     #await self.handle_upload(rx.upload_files(upload_id="upload2"))

# #     #@rx.event
# #     async def handle_upload(
# #         self, files: list[rx.UploadFile]
# #     ):
# #         """Handle the upload of file(s).

# #         Args:
# #             files: The uploaded files.
# #         """
# #         for file in files:
# #             upload_data = await file.read()
# #             outfile = rx.get_upload_dir() / file.name

# #             # Save the file.
# #             with outfile.open("wb") as file_object:
# #                 file_object.write(upload_data)
# #             # print("------------------------------------------------  deaders       -------------")
# #             # print(file.headers)
            
# #             # print("---------------------                ARCHIVOS                      -------------")
# #             # print(file.name)
# #             # print(file.size)
# #             # print(str(file))
# #             # # lista_separar_nombre=file.name.split(".")
# #             # # print(f" lista_separar_nombre::: {lista_separar_nombre}")

# #             lista_separar_nombre=file.name.split(".")
# #             #print(f" lista_separar_nombre::: {lista_separar_nombre}")
# #             extencion_archivo="" if lista_separar_nombre[-1] is None else lista_separar_nombre[-1]
# #             #print(f" lista_separar_nombre::: {lista_separar_nombre}")
# #             if extencion_archivo=="png" or extencion_archivo=="jpg" or extencion_archivo=="gif" or extencion_archivo=="webp":
# #             # Update the img var.
# #                 self.img.append(file.name)
# #             elif extencion_archivo=="mp4" :
# #                 self.videos.append(file.name)
# #             elif extencion_archivo=="pdf" :
# #                 self.pdf_s.append(file.name)
# #             else:
# #                 self.otros_archivos.append(file.name)
# #             # # Update the img var.
# #             # #self.img.append(file.name)
# #             # print("---------------------                ARCHIVOS                      -------------")
# #             # print(file.name)
# #             # print(file.size)
# #             # print(str(file))
# #             # # lista_separar_nombre=file.name.split(".")
# #             # # print(f" lista_separar_nombre::: {lista_separar_nombre}")
# #         self.no_selectedo_items=self.img

# color = "rgb(107,99,246)"


# def subir_archivos_varios():
#     """The main view."""
#     return rx.vstack(
#         rx.upload(
#             rx.vstack(
#                 rx.button(
#                     "Select File",
#                     color=color,
#                     bg="white",
#                     #border=f"1px solid {color}",
#                 ),
#                 rx.text(
#                     "Arrastre y suelte archivos aquí o haga clic para seleccionar archivos"
#                 ),
#             ),
#             id="upload2",
#             multiple=True,
#             accept={
#                 "application/pdf": [".pdf"],
#                 "image/png": [".png"],
#                 "image/jpeg": [".jpg", ".jpeg"],
#                 "image/gif": [".gif"],
#                 "image/webp": [".webp"],
#                 "text/html": [".html", ".htm"],
#                 "video/mp4":[".mp4"]
#             },
#             max_files=5,
#             disabled=False,
#             no_keyboard=True,
#             on_drop=MultimediaArchivoState.handle_upload(
#                 rx.upload_files(upload_id="upload2")
#             ),
#             border=f"1px dotted {color}",
#             padding="1em",
#         ),
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoState.img,
#                 lambda img: rx.vstack(
#                     rx.image(src=rx.get_upload_url(img)),
#                     rx.text(img),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         rx.divider(),
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoState.videos,
#                 lambda video: rx.vstack(
#                     rx.video(url=rx.get_upload_url(video)),
#                     rx.text(video),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         rx.divider(),
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoState.pdf_s,
#                 lambda pdf: rx.vstack(
#                     rx.image(url=rx.get_upload_url(pdf)),
#                     rx.text(pdf),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         rx.divider(),
#         rx.grid(
#             rx.foreach(
#                 MultimediaArchivoState.otros_archivos,
#                 lambda otros_: rx.vstack(
#                     rx.image(url=rx.get_upload_url(otros_)),
#                     rx.text(otros_),
#                 ),
#             ),
#             columns="2",
#             spacing="1",
#         ),
#         padding="1em",
#     )
