
import reflex as rx

from ..backend.leer_archivo_txt import leer_archivo_txt_file

class ArchivoState(rx.State):
    """The app state."""

    # The images to show.
    img: list[str]
    lines_texto:list[str]
    es_archivo_txt:bool=False

    async def handle_upload(self, files: list[rx.UploadFile]):
        self.es_archivo_txt=False
        """Handle the upload of file(s).

        Args:
            files: The uploaded files.
        """
        for file in files:
            upload_data = await file.read()
            outfile = rx.get_upload_dir() / file.filename

            # Save the file.
            with outfile.open("wb") as file_object:
                file_object.write(upload_data)

            # Update the img var.
            self.img.append(file.filename)
        
        #leer_archivo_txt_file(outfile)
        try:
            with open(outfile) as file_object:
                #leer=file_object.readlines()
                #print(leer)
                self.lines_texto.clear()
                for linea in file_object:
                    print(linea.rstrip())
                    self.lines_texto.append(linea)
                self.es_archivo_txt=True
        except :
            print("el archivo que se cargo no es un archivo txt")
        





