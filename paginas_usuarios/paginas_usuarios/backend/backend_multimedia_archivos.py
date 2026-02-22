from typing import Dict, List

#import numpy as np
#import pandas as pd
import reflex as rx
from datetime import datetime, timedelta
from .conexion import engine
#import openai

#from sqlmodel import asc, desc, func, or_, select
from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
from ..models.modelos_db import Archivo


nba_csv = "nbastats.csv"


class MultimediaArchivoState(rx.State):
    """The app state."""

    archivo_actual: Archivo = Archivo()
    archivos: list[Archivo] = []

    search_value: str = ""
    sort_value: str = ""
    sort_reverse: bool = False

    total_items: int = 0
    offset: int = 0
    limit: int = 12  # Number of rows per page
    #######################################  
    img: list[Archivo]=[]
    videos:list[Archivo]=[]
    pdf_s:list[Archivo]=[]
    otros_archivos:list[str]=[]

    img_nuevas: list[str]=[]
    videos_nuevas:list[str]=[]
    pdf_s_nuevas:list[str]=[]
    otros_archivos_nuevas:list[str]=[]

    selected_items: list[str] = []
    no_selectedo_items: list[str] = []
    

    EXTENSIONES_IMAGEN = {
        'jpg', 'jpeg', 'png', 'gif', 
        'bmp', 'webp', 'svg', 'tiff', 'ico'
    }
    EXTENSIONES_VIDEO = {
        'mp4', 'avi', 'mkv', 'mov', 'wmv', 
        'flv', 'webm', 'mpeg', 'mpg', '3gp'
    }
    EXTENSIONES_DOCUMENTO = {
        # Documentos de texto
        'pdf', 'doc', 'docx', 'odt', 'rtf',
        # Hojas de cálculo
        'xls', 'xlsx', 'ods', 'csv',
        # Presentaciones
        'ppt', 'pptx', 'odp',
        # Otros
        'epub', 'tex', 'pages'
    }

    # selected_items: Dict[str, List] = (
    #     all_items  # We add all items to the selected items by default
    # )
    # age: tuple[int, int] = (19, 40)
    # salary: tuple[int, int] = (0, 25000000)

    # @rx.event
    # def set_age(self, value: list[int | float]):
    #     self.age = (int(value[0]), int(value[1]))

    # @rx.event
    # def set_salary(self, value: list[int | float]):
    #     self.salary = (int(value[0]), int(value[1]))
    async def handle_upload(
        self, files: list[rx.UploadFile]
    ):
        self._limpiar_listas_archivos()
        """Handle the upload of file(s).

        Args:
            files: The uploaded files.
        """
        for file in files:
            upload_data = await file.read()
            outfile = rx.get_upload_dir() / file.name

            # Save the file.
            with outfile.open("wb") as file_object:
                file_object.write(upload_data)
          
            lista_separar_nombre=file.name.split(".")
            #print(f" lista_separar_nombre::: {lista_separar_nombre}  tamaño {file.size} bytes")
            extension_archivo="" if lista_separar_nombre[-1] is None else lista_separar_nombre[-1]
            #print(f" lista_separar_nombre::: {lista_separar_nombre}")
            if extension_archivo in self.EXTENSIONES_IMAGEN:
                if not (file.name in self.img_nuevas):
                    self.img_nuevas.append(file.name)
            elif extension_archivo in self.EXTENSIONES_VIDEO :
                if not (file.name in self.videos_nuevas):
                    self.videos_nuevas.append(file.name)
            elif extension_archivo in self.EXTENSIONES_DOCUMENTO :
                if not (file.name in self.pdf_s_nuevas):
                    self.pdf_s_nuevas.append(file.name)
            else:
                if not (file.name in self.otros_archivos_nuevas):
                    self.otros_archivos_nuevas.append(file.name)
          

    @rx.var(cache=True)
    def filtered_sorted_archivos(self) -> list[Archivo]:
        archivos = self.archivos

        # # Filter archivos based on selected item
        # if self.sort_value:
        #     if self.sort_value in ["tamano_bytes"]:
        #         archivos = sorted(
        #             archivos,
        #             key=lambda Archivo: float(getattr(Archivo, self.sort_value)),
        #             reverse=self.sort_reverse,
        #         )
        #     else:
        #         archivos = sorted(
        #             archivos,
        #             key=lambda Archivo: str(getattr(Archivo, self.sort_value)).lower(),
        #             reverse=self.sort_reverse,
        #         )

        # # Filter archivos based on search value
        # if self.search_value:
        #     search_value = self.search_value.lower()
        #     archivos = [
        #         Archivo
        #         for Archivo in archivos
        #         if any(
        #             search_value in str(getattr(Archivo, attr)).lower()
        #             for attr in [
        #                 "nombre",
        #                 "extension",
                        
        #             ]
        #         )
        #     ]

        return archivos

    @rx.var(cache=True)
    def page_number(self) -> int:
        return (self.offset // self.limit) + 1

    @rx.var(cache=True)
    def total_pages(self) -> int:
        return (self.total_items // self.limit) + (
            1 if self.total_items % self.limit else 0
        )

    @rx.var(cache=True, initial_value=[])
    def get_current_page(self) -> list[Archivo]:
        start_index = self.offset
        end_index = start_index + self.limit
        return self.filtered_sorted_archivos[start_index:end_index]

    def prev_page(self):
        if self.page_number > 1:
            self.offset -= self.limit

    def next_page(self):
        if self.page_number < self.total_pages:
            self.offset += self.limit

    def first_page(self):
        self.offset = 0

    def last_page(self):
        self.offset = (self.total_pages - 1) * self.limit

    def load_entries(self):
        # df = pd.read_csv(nba_csv)
        # df = df.replace("", np.nan)  # Replace empty strings with NaN
        # self.archivos = [Archivo(**row) for _, row in df.iterrows()]
        # self.total_items = len(self.archivos)
        """Get all Archivo from the database."""
        with Session(engine) as sesion:
            query = select(Archivo)
            if self.search_value:
                search_value = f"%{str(self.search_value).lower()}%"

                query = query.where(
                        or_(
                            #Archivo.grupo_paquete.ilike(search_value),
                            Archivo.nombre.ilike(search_value),
                            Archivo.extension.ilike(search_value),
                            #Archivo.ruta.ilike(search_value),
                                                       
                        )
                    )

            if self.sort_value:
                sort_column = getattr(Archivo, self.sort_value)
                # if self.sort_value == "tamano_bytes":
                #     order = desc(sort_column) if self.sort_reverse else asc(sort_column)
                # else:
                order = (
                        desc(func.lower(sort_column))
                        if self.sort_reverse
                        else asc(func.lower(sort_column))
                    )
                query = query.order_by(order)
            else:
                order = desc(Archivo.fecha_hora_registro) 
                query = query.order_by(order)

            self.archivos = sesion.exec(query).all()
            self.total_items = len(self.archivos)
            self._limpiar_listas_archivos_por_tipo() ######
            for arch in self.archivos:
                    
                #lista_separar_nombre=arch.split(".")
                #print(f" lista_separar_nombre::: {lista_separar_nombre}  tamaño {file.size} bytes")
                #extension_archivo="" if lista_separar_nombre[-1] is None else lista_separar_nombre[-1]
                #print(f" lista_separar_nombre::: {lista_separar_nombre}")
                if arch.extension in self.EXTENSIONES_IMAGEN:
                    #if not (f"{arch.nombre}.{arch.extension}" in self.img):
                    self.img.append(arch)
                elif arch.extension in self.EXTENSIONES_VIDEO :
                    #if not (f"{arch.nombre}.{arch.extension}" in self.videos):
                        self.videos.append(arch)
                elif arch.extension in self.EXTENSIONES_DOCUMENTO :
                    #if not (f"{arch.nombre}.{arch.extension}" in self.pdf_s):
                        self.pdf_s.append(arch)
                else:
                    #if not (f"{arch.nombre}.{arch.extension}" in self.otros_archivos):
                        self.otros_archivos.append(arch)

    # def toggle_sort(self):
    #     self.sort_reverse = not self.sort_reverse
    #     self.load_entries()

    def filter_borrar_busqueda(self):
        self.setvar("search_value", ""),
        self.load_entries()

    def sort_values(self, sort_value: str):
        self.sort_value = sort_value
        self.load_entries()
    
    def toggle_sort(self):
        self.sort_reverse = not self.sort_reverse
        self.load_entries()

    def filter_values(self, search_value):
        self.search_value = search_value
        self.load_entries()


    def get_archivo(self, archivo_: Archivo):
        self.archivo_actual = archivo_

    
    #########################################################################3


    def add_archivo_to_db(self):
    #"""Guarda archivos de diferentes tipos (imágenes, videos, PDFs, otros) en la base de datos"""
        try:
            with Session(engine) as sesion:
                # Combinar todas las listas de archivos
                todos_archivos = self.img_nuevas + self.videos_nuevas + self.pdf_s_nuevas + self.otros_archivos_nuevas
                
                #print(f"Total de archivos a procesar: {len(todos_archivos)}")
                fecha_hora_registroo=datetime.now()
                
                for nombre_archivo in todos_archivos:
                    # Manejo seguro del nombre del archivo
                    if not nombre_archivo or '.' not in nombre_archivo:
                        print(f"Archivo con nombre inválido: {nombre_archivo}")
                        continue
                    
                    # Extraer nombre y extensión
                    nombre_base, extension = self._extraer_nombre_y_extension(nombre_archivo)
                    
                    # Configurar el objeto archivo
                    archivo_nuevo=Archivo(
                        nombre=nombre_base,
                        extension=extension.lower(),
                        tamano_bytes=0,
                        fecha_hora_registro=fecha_hora_registroo

                    )
                    # self.archivo_actual.extension = extension.lower()  # Normalizar a minúsculas
                    # self.archivo_actual.nombre = nombre_base
                    # self.archivo_actual.tamano_bytes = 0  # Valor temporal, idealmente obtener el tamaño real
                    
                    #print(f"Procesando: {nombre_base}.{extension}")
                    
                    # Verificar si el archivo ya existe
                    if self._archivo_existe_en_db(sesion, nombre_base, extension):
                        yield rx.toast.error(
                            f"El archivo {nombre_base}.{extension} ya existe",
                            position="bottom-right"
                        )
                        continue
                    
                    # Guardar el nuevo archivo
                    sesion.add(archivo_nuevo)
                    sesion.commit()
                    sesion.refresh(archivo_nuevo)
                    
                    yield rx.toast.info(
                        f"Archivo {nombre_base}.{extension} agregado correctamente",
                        position="bottom-right"
                    )
                
                # Limpiar las listas después de procesar
                self._limpiar_listas_archivos()
                self.load_entries()
                
        except Exception as e:
            print(f"Error al agregar archivos: {str(e)}")
            yield rx.toast.error(
                "Ocurrió un error al procesar los archivos",
                position="bottom-right"
            )
    def tiene_extension_video(self,archivo:Archivo)->bool:
        return bool(archivo.extension.lower() in self.EXTENSIONES_VIDEO)
    
    def tiene_extension_imagen(self,archivo:Archivo)->bool:
        return bool(archivo.extension.lower() in self.EXTENSIONES_IMAGEN)
    
    def tiene_extension_pdf(self,archivo:Archivo)->bool:
        return archivo.extension.lower() in self.EXTENSIONES_DOCUMENTO
    
    def _extraer_nombre_y_extension(self, nombre_archivo: str) -> tuple[str, str]:
        """Extrae el nombre base y la extensión de un archivo"""
        partes = nombre_archivo.rsplit('.', 1)  # Dividir por el último punto
        if len(partes) == 1:
            return partes[0], ''  # Caso sin extensión
        return partes[0], partes[1]

    def _archivo_existe_en_db(self, session: Session, nombre: str, extension: str) -> bool:
        """Verifica si un archivo ya existe en la base de datos"""
        return bool(session.exec(
            select(Archivo).where(
                and_(
                    Archivo.nombre == nombre,
                    Archivo.extension == extension.lower()
                )
            )
        ).first())

    def _limpiar_listas_archivos(self):
        """Limpia todas las listas de archivos"""
        self.img_nuevas.clear()
        self.videos_nuevas.clear()
        self.pdf_s_nuevas.clear()
        self.otros_archivos_nuevas.clear()

    def _limpiar_listas_archivos_por_tipo(self):
        """Limpia todas las listas de archivos"""
        self.img.clear()
        self.videos.clear()
        self.pdf_s.clear()
        self.otros_archivos.clear()

    def update_archivo_to_db(self, form_data: dict):
        # print("   lllllllllllllllll             update_costo_to_db  ")
        # print(form_data)
        pass
        # with Session(engine) as sesion:
        #     archivo_ = sesion.exec(
        #         select(Archivo).where(Archivo.id == self.archivo_actual.id)
        #     ).first()
        #     print(f"Procesando: {archivo_.nombre}.{archivo_.extension}")
                    
        #     #         # Verificar si el archivo ya existe
        #     if self._archivo_existe_en_db(sesion, archivo_.nombre, archivo_.extension):
        #         yield rx.toast.error(
        #             f"El archivo {archivo_.nombre}.{archivo_.extension} ya existe no se pudo editar",
        #                     position="bottom-right"
        #         )
        #         #continue
        #     else:
        #         #archivo_.set(**form_data)
        #         # archivo_.tamano_bytes=int(form_data["tamano_bytes"])
        #         # archivo_.ruta=form_data["ruta"]
        #         #archivo_.extension=form_data["extension"]
        #         archivo_.nombre=form_data["nombre"]
        #         #archivo_.grupo_paquete=form_data["grupo_paquete"]
        #         sesion.add(archivo_)
        #         sesion.commit()
        #         sesion.refresh(archivo_)
        #         self.archivo_actual = archivo_
        # self.load_entries()
        # return rx.toast.info(
        #     f"Archivo {self.archivo_actual.nombre}.{self.archivo_actual.extension} se ha actualizado.",
        #     position="bottom-right",
        # )


    def delete_archivo(self, archivo_eliminar: Archivo):
        """Delete a customer from the database."""
        with Session(engine) as sesion:
            _archivo_ = sesion.exec(select(Archivo).where(Archivo.id == archivo_eliminar.id)).first()
            sesion.delete(_archivo_)
            sesion.commit()
        self.load_entries()
        return rx.toast.info(
             f"Archivo {archivo_eliminar.nombre}.{archivo_eliminar.extension}  se ha Eliminado.",
        )
    # @rx.var(cache=True)
    # def get_age_salary_chart_data(self) -> list[dict]:
    #     age_salary_data = {}
    #     age_count = {}

    #     for Archivo in self.archivos:
    #         if (
    #             not pd.isna(Archivo.age)
    #             and not pd.isna(Archivo.salary)
    #             and Archivo.team in self.selected_items["teams"]
    #             and Archivo.college in self.selected_items["colleges"]
    #             and Archivo.position in self.selected_items["positions"]
    #             and self.age[0] <= Archivo.age <= self.age[1]
    #             and self.salary[0] <= float(Archivo.salary) <= self.salary[1]
    #         ):
    #             age = Archivo.age
    #             if age not in age_salary_data:
    #                 age_salary_data[age] = 0
    #                 age_count[age] = 0

    #             age_salary_data[age] += float(Archivo.salary)
    #             age_count[age] += 1

    #     return [
    #         {
    #             "age": age,
    #             "average salary": round(
    #                 age_salary_data.get(age, 0) / age_count.get(age, 1), 2
    #             ),
    #         }
    #         for age in range(self.age[0], self.age[1] + 1)  # Ensure we include all ages
    #     ]

    # @rx.var(cache=True)
    # def get_position_salary_chart_data(self) -> list[dict]:
    #     position_salary_data = {}
    #     position_count = {}

    #     for Archivo in self.archivos:
    #         if (
    #             not pd.isna(Archivo.position)
    #             and not pd.isna(Archivo.salary)
    #             and Archivo.team in self.selected_items["teams"]
    #             and Archivo.college in self.selected_items["colleges"]
    #             and Archivo.position in self.selected_items["positions"]
    #             and self.age[0] <= Archivo.age <= self.age[1]
    #             and self.salary[0] <= float(Archivo.salary) <= self.salary[1]
    #         ):
    #             position = Archivo.position
    #             if position not in position_salary_data:
    #                 position_salary_data[position] = 0
    #                 position_count[position] = 0

    #             position_salary_data[position] += float(Archivo.salary)
    #             position_count[position] += 1

    #     return [
    #         {
    #             "position": position,
    #             "average salary": round(
    #                 position_salary_data[position] / position_count[position], 2
    #             ),
    #         }
    #         for position in position_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_team_salary_chart_data(self) -> list[dict]:
    #     team_salary_data = {}
    #     team_count = {}

    #     for Archivo in self.archivos:
    #         if (
    #             not pd.isna(Archivo.team)
    #             and not pd.isna(Archivo.salary)
    #             and Archivo.team in self.selected_items["teams"]
    #             and Archivo.college in self.selected_items["colleges"]
    #             and Archivo.position in self.selected_items["positions"]
    #             and self.age[0] <= Archivo.age <= self.age[1]
    #             and self.salary[0] <= float(Archivo.salary) <= self.salary[1]
    #         ):
    #             team = Archivo.team
    #             if team not in team_salary_data:
    #                 team_salary_data[team] = 0
    #                 team_count[team] = 0

    #             team_salary_data[team] += float(Archivo.salary)
    #             team_count[team] += 1

    #     return [
    #         {
    #             "team": team,
    #             "average salary": round(team_salary_data[team] / team_count[team], 2),
    #         }
    #         for team in team_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_college_salary_chart_data(self) -> list[dict]:
    #     college_salary_data = {}
    #     college_count = {}

    #     for Archivo in self.archivos:
    #         if (
    #             not pd.isna(Archivo.college)
    #             and not pd.isna(Archivo.salary)
    #             and Archivo.team in self.selected_items["teams"]
    #             and Archivo.college in self.selected_items["colleges"]
    #             and Archivo.position in self.selected_items["positions"]
    #             and self.age[0] <= Archivo.age <= self.age[1]
    #             and self.salary[0] <= float(Archivo.salary) <= self.salary[1]
    #         ):
    #             college = Archivo.college
    #             if college not in college_salary_data:
    #                 college_salary_data[college] = 0
    #                 college_count[college] = 0

    #             college_salary_data[college] += float(Archivo.salary)
    #             college_count[college] += 1

    #     return [
    #         {
    #             "college": college,
    #             "average salary": round(
    #                 college_salary_data[college] / college_count[college], 2
    #             ),
    #         }
    #         for college in college_salary_data
    #     ]

    # @rx.var(cache=True)
    # def get_team_age_average_data(self) -> list[dict]:
    #     team_age_data = {}
    #     team_count = {}

    #     for Archivo in self.archivos:
    #         if (
    #             not pd.isna(Archivo.team)
    #             and not pd.isna(Archivo.age)
    #             and Archivo.team in self.selected_items["teams"]
    #             and Archivo.college in self.selected_items["colleges"]
    #             and Archivo.position in self.selected_items["positions"]
    #             and self.age[0] <= Archivo.age <= self.age[1]
    #             and self.salary[0] <= float(Archivo.salary) <= self.salary[1]
    #         ):
    #             team = Archivo.team
    #             if team not in team_age_data:
    #                 team_age_data[team] = []
    #                 team_count[team] = 0

    #             team_age_data[team].append(Archivo.age)
    #             team_count[team] += 1

    #     return [
    #         {
    #             "team": team,
    #             "average age": round(sum(ages) / team_count[team], 2),
    #         }
    #         for team, ages in team_age_data.items()
    #     ]

    # @rx.var(cache=True)
    # def get_position_age_average_data(self) -> list[dict]:
    #     position_age_data = {}
    #     position_count = {}

    #     for Archivo in self.archivos:
    #         if (
    #             not pd.isna(Archivo.position)
    #             and not pd.isna(Archivo.age)
    #             and Archivo.team in self.selected_items["teams"]
    #             and Archivo.college in self.selected_items["colleges"]
    #             and Archivo.position in self.selected_items["positions"]
    #             and self.age[0] <= Archivo.age <= self.age[1]
    #             and self.salary[0] <= float(Archivo.salary) <= self.salary[1]
    #         ):
    #             position = Archivo.position
    #             if position not in position_age_data:
    #                 position_age_data[position] = []
    #                 position_count[position] = 0

    #             position_age_data[position].append(Archivo.age)
    #             position_count[position] += 1

    #     return [
    #         {
    #             "position": position,
    #             "average age": round(sum(ages) / position_count[position], 2),
    #         }
    #         for position, ages in position_age_data.items()
    #     ]

    # def add_selected(self, list_name: str, item: str):
    #     self.selected_items[list_name].append(item)

    # def remove_selected(self, list_name: str, item: str):
    #     self.selected_items[list_name].remove(item)

    # def add_all_selected(self, list_name: str):
    #     self.selected_items[list_name] = list(all_items[list_name])

    # def clear_selected(self, list_name: str):
    #     self.selected_items[list_name].clear()

    # def random_selected(self, list_name: str):
    #     self.selected_items[list_name] = np.random.choice(
    #         all_items[list_name],
    #         size=np.random.randint(1, len(all_items[list_name]) + 1),
    #         replace=False,
    #     ).tolist()



# from datetime import datetime, timedelta
# from .conexion import engine
# #import openai
# import reflex as rx
# #from sqlmodel import asc, desc, func, or_, select
# from sqlmodel import select,Session,and_,or_,asc, desc, func,cast, String
# from ..models.modelos_db import Archivo


# class MultimediaArchivoState(rx.State):

#     archivo_actual: Archivo = Archivo()
#     archivos: list[Archivo] = []

#     length: int = 1000
#     search_value: str = ""
#     sort_value: str = ""
#     sort_reverse: bool = False

#     #########  atributos de archivo
#     grupo_paquete:str=""
#     #######################################  
#     img: list[str]=[]
#     videos:list[str]=[]
#     pdf_s:list[str]=[]
#     otros_archivos:list[str]=[]

#     selected_items: list[str] = []
#     no_selectedo_items: list[str] = []
    

#     EXTENSIONES_IMAGEN = {
#         'jpg', 'jpeg', 'png', 'gif', 
#         'bmp', 'webp', 'svg', 'tiff', 'ico'
#     }
#     EXTENSIONES_VIDEO = {
#         'mp4', 'avi', 'mkv', 'mov', 'wmv', 
#         'flv', 'webm', 'mpeg', 'mpg', '3gp'
#     }
#     EXTENSIONES_DOCUMENTO = {
#         # Documentos de texto
#         'pdf', 'doc', 'docx', 'odt', 'rtf',
#         # Hojas de cálculo
#         'xls', 'xlsx', 'ods', 'csv',
#         # Presentaciones
#         'ppt', 'pptx', 'odp',
#         # Otros
#         'epub', 'tex', 'pages'
#     }

#     # def add_selected(self,  item: str):
#     #     self.selected_items.append(self.no_selectedo_items.remove(item))

#     # def remove_selected(self,  item: str):
#     #     self.no_selectedo_items.append(self.selected_items.remove(item))

#     # def add_all_selected(self):
#     #     #self.cargar_imagenes
#     #     self.no_selectedo_items.clear()
#     #     self.selected_items=self.img

#     # def clear_selected(self):
#     #     #self.cargar_imagenes
#     #     self.selected_items.clear()
#     #     self.no_selectedo_items=self.img

#     # def random_selected(self):
#     #     self.selected_items = np.random.choice(
#     #         all_items[list_name],
#     #         size=np.random.randint(1, len(all_items[list_name]) + 1),
#     #         replace=False,
#     #     ).tolist()
#     # The images to show.
#     #
#     # @rx.event
#     # async def cargar_imagenes(self):
#     #     #files: list[rx.UploadFile]
#     #     files=rx.upload_files(upload_id="upload2")
#     #     for file in files:
#     #         upload_data = await file.read()
#     #         outfile = rx.get_upload_dir() / file.name#filename

#     #         # Save the file.
#     #         with outfile.open("wb") as file_object:
#     #             file_object.write(upload_data)

#     #         # print("------------------------------------------------  deaders       -------------")
#     #         # print(file.headers)
            
#     #         lista_separar_nombre=file.name.split(".")
#     #         print(f" lista_separar_nombre::: {lista_separar_nombre}")
#     #         if lista_separar_nombre[2]=="png" or lista_separar_nombre[2]=="jpg" or lista_separar_nombre[2]=="gif" or lista_separar_nombre[2]=="webp":
#     #         # Update the img var.
#     #             self.img.append(file.name)
#     #         elif lista_separar_nombre[2]=="mp4" :
#     #             self.videos.append(file.name)
#     #         elif lista_separar_nombre[2]=="pdf" :
#     #             self.pdf_s.append(file.name)
#     #         else:
#     #             self.otros_archivos.append(file.name)
#     #         print("---------------------                ARCHIVOS                      -------------")
#     #         print(file.name)
#     #         print(file.size)
#     #         print(str(file))
#     #     self.no_selectedo_items=self.img

#     #     #async with self:
#     #     #await self.handle_upload(rx.upload_files(upload_id="upload2"))

#     #@rx.event
#     async def handle_upload(
#         self, files: list[rx.UploadFile]
#     ):
#         """Handle the upload of file(s).

#         Args:
#             files: The uploaded files.
#         """
#         for file in files:
#             upload_data = await file.read()
#             outfile = rx.get_upload_dir() / file.name

#             # Save the file.
#             with outfile.open("wb") as file_object:
#                 file_object.write(upload_data)
#             # print("------------------------------------------------  deaders       -------------")
#             # print(file.headers)
            
#             #print("---------------------                ARCHIVOS                      -------------")
#             # print(file.name)
#             # print(file.size)
#             # print(str(file))
#             # # lista_separar_nombre=file.name.split(".")
#             # # print(f" lista_separar_nombre::: {lista_separar_nombre}")

#             lista_separar_nombre=file.name.split(".")
#             #print(f" lista_separar_nombre::: {lista_separar_nombre}  tamaño {file.size} bytes")
#             extension_archivo="" if lista_separar_nombre[-1] is None else lista_separar_nombre[-1]
#             #print(f" lista_separar_nombre::: {lista_separar_nombre}")
#             if extension_archivo in self.EXTENSIONES_IMAGEN:
#                 if not (file.name in self.img):
#                     self.img.append(file.name)
#             elif extension_archivo in self.EXTENSIONES_VIDEO :
#                 if not (file.name in self.videos):
#                     self.videos.append(file.name)
#             elif extension_archivo in self.EXTENSIONES_DOCUMENTO :
#                 if not (file.name in self.pdf_s):
#                     self.pdf_s.append(file.name)
#             else:
#                 if not (file.name in self.otros_archivos):
#                     self.otros_archivos.append(file.name)
#             # # Update the img var.
#             # #self.img.append(file.name)
#             # print("---------------------                ARCHIVOS                      -------------")
#             # print(file.name)
#             # print(file.size)
#             # print(str(file))
#             # # lista_separar_nombre=file.name.split(".")
#             # # print(f" lista_separar_nombre::: {lista_separar_nombre}")
#         # print("mostrando los archivos cargados")
#         # print(f"imagenes :: {self.img}")
#         # print(f"videos :: {self.videos}")
#         # print(f"pdfss :: {self.pdf_s}")
#         # print(f"otros archivos :: {self.otros_archivos}")


#     @rx.event
#     def set_length(self, value: list[int | float]):
#         self.length = int(value[0])

#     def load_entries(self) -> list[Archivo]:
#         """Get all Archivo from the database."""
#         with Session(engine) as sesion:
#             query = select(Archivo)
#             if self.search_value:
#                 search_value = f"%{str(self.search_value).lower()}%"

#                 query = query.where(
#                         or_(
#                             #Archivo.grupo_paquete.ilike(search_value),
#                             Archivo.nombre.ilike(search_value),
#                             Archivo.extension.ilike(search_value),
#                             #Archivo.ruta.ilike(search_value),
                                                       
#                         )
#                     )

#             if self.sort_value:
#                 sort_column = getattr(Archivo, self.sort_value)
#                 # if self.sort_value == "tamano_bytes":
#                 #     order = desc(sort_column) if self.sort_reverse else asc(sort_column)
#                 # else:
#                 order = (
#                         desc(func.lower(sort_column))
#                         if self.sort_reverse
#                         else asc(func.lower(sort_column))
#                     )
#                 query = query.order_by(order)

#             self.archivos = sesion.exec(query).all()

#     def sort_values(self, sort_value: str):
#         self.sort_value = sort_value
#         self.load_entries()

#     def toggle_sort(self):
#         self.sort_reverse = not self.sort_reverse
#         self.load_entries()

#     def filter_values(self, search_value):
#         self.search_value = search_value
#         self.load_entries()

#     def get_archivo(self, archivo_: Archivo):
#         self.archivo_actual = archivo_
    
#     # def guardar_lista_en_db(self,lista_archivos:list[str]):
#     #     with Session(engine) as sesion:
#     #         print("lista de archivos ,,, listo para guardad a db")
#     #         print(lista_archivos)
#     #         for nombre_img in lista_archivos:
#     #             lista_separar_nombre=nombre_img.split(".")
#     #             print(f" lista_separar_nombre::: {lista_separar_nombre}")
#     #             #extension_archivo="" if lista_separar_nombre[-1] is None else lista_separar_nombre[-1]
#     #             extension_archivo=lista_separar_nombre.pop(-1)
#     #             nombre_arch=""
#     #             for nombre_ in lista_separar_nombre:
#     #                 nombre_arch=nombre_arch+nombre_
#     #             #if extension_archivo in self.EXTENSIONES_IMAGEN:
#     #             self.archivo_actual.extension=extension_archivo
#     #             self.archivo_actual.nombre=nombre_arch
#     #             self.archivo_actual.tamano_bytes=0
                            
#     #             if sesion.exec(
#     #                 select(Archivo).where(and_(Archivo.nombre == self.archivo_actual.nombre,Archivo.extension == self.archivo_actual.extension))
#     #             ).first():
#     #                 yield rx.toast.error(F"El archivo : {self.archivo_actual.nombre}.{self.archivo_actual.extension}  ya existe")
#     #             else:
#     #                 sesion.add(self.archivo_actual)
#     #                 sesion.commit()
#     #                 sesion.refresh(self.archivo_actual)
        
#     #                 yield rx.toast.info(
#     #                     f"Archivos {self.archivo_actual.nombre}.{self.archivo_actual.extension} se ha adicionado.",
#     #                     position="bottom-right",
#     #                 )
#     #rx.event(background=True)
#     # def add_archivo_to_db(self):
#     #     print("add_archivossssssssssssssss_to_db")
#     #     #self.guardar_lista_en_db(self.img)
#     #     # #pass
#     #     # # print("                add_costo_to_db  ")
#     #     # # print(form_data)
#     #     # # #self.archivo_actual = Archivo(**form_data)
#     #     # # self.archivo_actual.tamano_bytes=-1#""#-1 if float(form_data["tamano_bytes"]) is None else float(form_data["tamano_bytes"])
#     #     # # self.archivo_actual.ruta=""#form_data["ruta"]
#     #     # # self.archivo_actual.extension=""#form_data["extension"]
#     #     # # self.archivo_actual.nombre=""#form_data["nombre"]
#     #     # # #self.archivo_actual.grupo_paquete=form_data["grupo_paquete"]
#     #     with Session(engine) as sesion:
#     #         lista_de_archivos:list[str]=[]
#     #         lista_de_archivos.extend(self.img)
#     #         lista_de_archivos.extend(self.videos)
#     #         lista_de_archivos.extend(self.pdf_s)
#     #         lista_de_archivos.extend(self.otros_archivos)
#     #         print(f"listaa de archivos : {lista_de_archivos}")
            
#     #         for nombre_img in lista_de_archivos:
#     #             lista_separar_nombre=nombre_img.split(".")
#     #             print(f" lista_separar_nombre::: {lista_separar_nombre}")
#     #             #extension_archivo="" if lista_separar_nombre[-1] is None else lista_separar_nombre[-1]
#     #             extension_archivo=lista_separar_nombre.pop(-1)
#     #             nombre_arch=""
#     #             for nombre_ in lista_separar_nombre:
#     #                 nombre_arch=nombre_arch+nombre_
#     #             #if extension_archivo in self.EXTENSIONES_IMAGEN:
#     #             self.archivo_actual.extension=extension_archivo
#     #             self.archivo_actual.nombre=nombre_arch
#     #             self.archivo_actual.tamano_bytes=0
#     #             print(f"nombre:: {nombre_arch}       extension:: {extension_archivo}")
#     #             if sesion.exec(
#     #                 select(Archivo).where(and_(Archivo.nombre == self.archivo_actual.nombre,Archivo.extension == self.archivo_actual.extension))
#     #             ).first():
#     #                 yield rx.toast.error(F"El archivo : {self.archivo_actual.nombre}.{self.archivo_actual.extension}  ya existe")
#     #             else:
#     #                 sesion.add(self.archivo_actual)
#     #                 sesion.commit()
#     #                 sesion.refresh(self.archivo_actual)
        
#     #                 yield rx.toast.info(
#     #                     f"Archivos {self.archivo_actual.nombre}.{self.archivo_actual.extension} se ha adicionado.",
#     #                     position="bottom-right",
#     #                 )
#     #     self.img.clear()
#     #     self.videos.clear()
#     #     self.pdf_s.clear()
#     #     self.otros_archivos.clear()
#     #     self.load_entries()

#     def add_archivo_to_db(self):
#     #"""Guarda archivos de diferentes tipos (imágenes, videos, PDFs, otros) en la base de datos"""
#         try:
#             with Session(engine) as sesion:
#                 # Combinar todas las listas de archivos
#                 todos_archivos = self.img + self.videos + self.pdf_s + self.otros_archivos
                
#                 #print(f"Total de archivos a procesar: {len(todos_archivos)}")
                
#                 for nombre_archivo in todos_archivos:
#                     # Manejo seguro del nombre del archivo
#                     if not nombre_archivo or '.' not in nombre_archivo:
#                         print(f"Archivo con nombre inválido: {nombre_archivo}")
#                         continue
                    
#                     # Extraer nombre y extensión
#                     nombre_base, extension = self._extraer_nombre_y_extension(nombre_archivo)
                    
#                     # Configurar el objeto archivo
#                     archivo_nuevo=Archivo(
#                         nombre=nombre_base,
#                         extension=extension.lower(),
#                         tamano_bytes=0
#                     )
#                     # self.archivo_actual.extension = extension.lower()  # Normalizar a minúsculas
#                     # self.archivo_actual.nombre = nombre_base
#                     # self.archivo_actual.tamano_bytes = 0  # Valor temporal, idealmente obtener el tamaño real
                    
#                     #print(f"Procesando: {nombre_base}.{extension}")
                    
#                     # Verificar si el archivo ya existe
#                     if self._archivo_existe_en_db(sesion, nombre_base, extension):
#                         yield rx.toast.error(
#                             f"El archivo {nombre_base}.{extension} ya existe",
#                             position="bottom-right"
#                         )
#                         continue
                    
#                     # Guardar el nuevo archivo
#                     sesion.add(archivo_nuevo)
#                     sesion.commit()
#                     sesion.refresh(archivo_nuevo)
                    
#                     yield rx.toast.info(
#                         f"Archivo {nombre_base}.{extension} agregado correctamente",
#                         position="bottom-right"
#                     )
                
#                 # Limpiar las listas después de procesar
#                 self._limpiar_listas_archivos()
#                 self.load_entries()
                
#         except Exception as e:
#             print(f"Error al agregar archivos: {str(e)}")
#             yield rx.toast.error(
#                 "Ocurrió un error al procesar los archivos",
#                 position="bottom-right"
#             )
#     def tiene_extension_video(self,archivo:Archivo)->bool:
#         return bool(archivo.extension.lower() in self.EXTENSIONES_VIDEO)
    
#     def tiene_extension_imagen(self,archivo:Archivo)->bool:
#         return bool(archivo.extension.lower() in self.EXTENSIONES_IMAGEN)
    
#     def tiene_extension_pdf(self,archivo:Archivo)->bool:
#         return archivo.extension.lower() in self.EXTENSIONES_DOCUMENTO
    
#     def _extraer_nombre_y_extension(self, nombre_archivo: str) -> tuple[str, str]:
#         """Extrae el nombre base y la extensión de un archivo"""
#         partes = nombre_archivo.rsplit('.', 1)  # Dividir por el último punto
#         if len(partes) == 1:
#             return partes[0], ''  # Caso sin extensión
#         return partes[0], partes[1]

#     def _archivo_existe_en_db(self, session: Session, nombre: str, extension: str) -> bool:
#         """Verifica si un archivo ya existe en la base de datos"""
#         return bool(session.exec(
#             select(Archivo).where(
#                 and_(
#                     Archivo.nombre == nombre,
#                     Archivo.extension == extension.lower()
#                 )
#             )
#         ).first())

#     def _limpiar_listas_archivos(self):
#         """Limpia todas las listas de archivos"""
#         self.img.clear()
#         self.videos.clear()
#         self.pdf_s.clear()
#         self.otros_archivos.clear()

#     def update_archivo_to_db(self, form_data: dict):
#         # print("   lllllllllllllllll             update_costo_to_db  ")
#         # print(form_data)
#         pass
#         # with Session(engine) as sesion:
#         #     archivo_ = sesion.exec(
#         #         select(Archivo).where(Archivo.id == self.archivo_actual.id)
#         #     ).first()
#         #     print(f"Procesando: {archivo_.nombre}.{archivo_.extension}")
                    
#         #     #         # Verificar si el archivo ya existe
#         #     if self._archivo_existe_en_db(sesion, archivo_.nombre, archivo_.extension):
#         #         yield rx.toast.error(
#         #             f"El archivo {archivo_.nombre}.{archivo_.extension} ya existe no se pudo editar",
#         #                     position="bottom-right"
#         #         )
#         #         #continue
#         #     else:
#         #         #archivo_.set(**form_data)
#         #         # archivo_.tamano_bytes=int(form_data["tamano_bytes"])
#         #         # archivo_.ruta=form_data["ruta"]
#         #         #archivo_.extension=form_data["extension"]
#         #         archivo_.nombre=form_data["nombre"]
#         #         #archivo_.grupo_paquete=form_data["grupo_paquete"]
#         #         sesion.add(archivo_)
#         #         sesion.commit()
#         #         sesion.refresh(archivo_)
#         #         self.archivo_actual = archivo_
#         # self.load_entries()
#         # return rx.toast.info(
#         #     f"Archivo {self.archivo_actual.nombre}.{self.archivo_actual.extension} se ha actualizado.",
#         #     position="bottom-right",
#         # )


#     def delete_archivo(self, archivo_eliminar: Archivo):
#         """Delete a customer from the database."""
#         with Session(engine) as sesion:
#             _archivo_ = sesion.exec(select(Archivo).where(Archivo.id == archivo_eliminar.id)).first()
#             sesion.delete(_archivo_)
#             sesion.commit()
#         self.load_entries()
#         return rx.toast.info(
#              f"Archivo {archivo_eliminar.nombre}.{archivo_eliminar.extension}  se ha Eliminado.",
#         )