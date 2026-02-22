from reflex.components.radix.themes.base import (
    LiteralAccentColor,
)

from typing import List, Dict


matiz_horario: Dict[str, List] = {
        "11": ["08-09","Lunes"],
        "12": ["08-09","Martes"],
        "13": ["08-09","Miercoles"],
        "14": ["08-09","Jueves"],
        "15": ["08-09","Viernes"],
        "16": ["08-09","Sábado"],

        "21": ["09-10","Lunes"],
        "22": ["09-10","Martes"],
        "23": ["09-10","Miercoles"],
        "24": ["09-10","Jueves"],
        "25": ["09-10","Viernes"],
        "26": ["09-10","Sábado"],

        "31": ["10-11","Lunes"],
        "32": ["10-11","Martes"],
        "33": ["10-11","Miercoles"],
        "34": ["10-11","Jueves"],
        "35": ["10-11","Viernes"],
        "36": ["10-11","Sábado"],

        "41": ["11-12","Lunes"],
        "42": ["11-12","Martes"],
        "43": ["11-12","Miercoles"],
        "44": ["11-12","Jueves"],
        "45": ["11-12","Viernes"],
        "46": ["11-12","Sábado"],

        "51": ["12-13","Lunes"],
        "52": ["12-13","Martes"],
        "53": ["12-13","Miercoles"],
        "54": ["12-13","Jueves"],
        "55": ["12-13","Viernes"],
        "56": ["12-13","Sábado"],

        "61": ["13-14","Lunes"],
        "62": ["13-14","Martes"],
        "63": ["13-14","Miercoles"],
        "64": ["13-14","Jueves"],
        "65": ["13-14","Viernes"],
        "66": ["13-14","Sábado"],

        "71": ["14-15","Lunes"],
        "72": ["14-15","Martes"],
        "73": ["14-15","Miercoles"],
        "74": ["14-15","Jueves"],
        "75": ["14-15","Viernes"],
        "76": ["14-15","Sábado"],

        "81": ["15-16","Lunes"],
        "82": ["15-16","Martes"],
        "83": ["15-16","Miercoles"],
        "84": ["15-16","Jueves"],
        "85": ["15-16","Viernes"],
        "86": ["15-16","Sábado"],

        "91": ["16-17","Lunes"],
        "92": ["16-17","Martes"],
        "93": ["16-17","Miercoles"],
        "94": ["16-17","Jueves"],
        "95": ["16-17","Viernes"],
        "96": ["16-17","Sábado"],

        "101": ["17-18","Lunes"],
        "102": ["17-18","Martes"],
        "103": ["17-18","Miercoles"],
        "104": ["17-18","Jueves"],
        "105": ["17-18","Viernes"],
        "106": ["17-18","Sábado"],

        "111": ["18-19","Lunes"],
        "112": ["18-19","Martes"],
        "113": ["18-19","Miercoles"],
        "114": ["18-19","Jueves"],
        "115": ["18-19","Viernes"],
        "116": ["18-19","Sábado"],

        "121": ["19-20","Lunes"],
        "122": ["19-20","Martes"],
        "123": ["19-20","Miercoles"],
        "124": ["19-20","Jueves"],
        "125": ["19-20","Viernes"],
        "126": ["19-20","Sábado"],

        "131": ["20-21","Lunes"],
        "132": ["20-21","Martes"],
        "133": ["20-21","Miercoles"],
        "134": ["20-21","Jueves"],
        "135": ["20-21","Viernes"],
        "136": ["20-21","Sábado"],

        "141": ["21-22","Lunes"],
        "142": ["21-22","Martes"],
        "143": ["21-22","Miercoles"],
        "144": ["21-22","Jueves"],
        "145": ["21-22","Viernes"],
        "146": ["21-22","Sábado"],
}
#["Lasin I", "Lasin II", "P5-A2"]
diccionario_laboratorios:Dict[str,List]=     {"Lasin I":["11","13","21","23"],"Lasin II":[],"P5-A2":[]}
paquetes_con_horario:Dict[str,List]=     {"Python I - Lic. Juan Gabriel Rios - A":["11","13","21","23"]}
paquetes_con_horario_color:Dict[str,str]={"Python I - Lic. Juan Gabriel Rios - A":"purple"}

paquetes_con_horario_laboratorio:Dict[str,str]={"Python I - Lic. Juan Gabriel Rios - A":"Lasin I"}

paquetes_con_inscritos:Dict[str,str]={"Python I - Lic. Juan Gabriel Rios - A":"0"}


    
matriz_cod_celda_horario_22 = [["11","12","13","14","15","16"]
          ,["21","22","23","24","25","26"]
          ,["31","32","33","34","35","36"]
          ,["41","42","43","44","45","46"]

          ,["51","52","53","54","55","56"]
          ,["61","62","63","64","65","66"]
          ,["71","72","73","74","75","76"]
          ,["81","82","83","84","85","86"]

          ,["91","92","93","94","95","96"]
          ,["101","102","103","104","105","106"]
          ,["111","112","113","114","115","116"]
          ,["121","122","123","124","125","126"]

          ,["131","132","133","134","135","136"]
          ,["141","142","143","144","145","146"]
    
]
horas_33 = [
    "08-09",
    "09-10",
    "10-11",
    "11-12",

    "12-13",
    "13-14",
    "14-15",
    "15-16",

    "16-17",
    "17-18",
    "18-19",
    "19-20",

    "20-21",
    "21-22"
]
lista_colores:list[LiteralAccentColor] = ['crimson', 'pink', 'plum', 'purple', 'violet', 'iris', 'indigo', 'blue', 'cyan', 'teal', 'jade', 'brown', 'orange', 'sky', 'mint', 'lime', 'yellow', 'amber', 'gold', 'bronze', 'gray']
