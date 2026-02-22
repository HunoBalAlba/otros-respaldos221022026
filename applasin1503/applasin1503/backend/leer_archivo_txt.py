

def leer_archivo_txt_file(outfile):
    print("tratando de leer el archivo txt .........................................")
    with open("outfile") as file_object:
        leer=file_object.readline()
        print(leer)

