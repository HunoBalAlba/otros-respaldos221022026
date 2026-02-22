import reflex as rx
from ..backend.estado_global import EstadoGlobal

# Componente de entrada de texto con validación
def campo_entrada(etiqueta, tipo, variable, mensaje_error):
    return rx.vstack(
        rx.text(etiqueta),
        rx.input(type=tipo, on_change=variable),
        rx.cond(EstadoGlobal.error, rx.text(mensaje_error, color="red")),
        spacing="2"
    )

# Componente de botón
def boton_accion(texto, on_click):
    return rx.button(texto, on_click=on_click)#from ..backend.estado_global import EstadoGlobal