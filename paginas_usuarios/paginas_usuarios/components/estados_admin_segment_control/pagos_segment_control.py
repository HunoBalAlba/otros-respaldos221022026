import reflex as rx

class SegmentedStatePago(rx.State):
    control: str = "efectivo"

def vista_pagos_administrador() -> rx.Component:
    return rx.vstack(
            rx.scroll_area(
                rx.segmented_control.root(
                    rx.segmented_control.item("Pago efectivo", value="efectivo"),
                    rx.segmented_control.item("Pago electrónico", value="electronico"),
                    on_change=SegmentedStatePago.setvar("control"),
                    value=SegmentedStatePago.control,
                ),
                scrollbars="horizontal",
            ),
            rx.cond(
                SegmentedStatePago.control == "efectivo",
                rx.card(
                    vista_pagos_administrador_efectivo(),
                    width="100%",
                ),
                rx.cond(
                    SegmentedStatePago.control == "electronico",
                    rx.card(
                        vista_pagos_administrador_electronico(),
                        width="100%",
                    ),
                    rx.text("Selecciona una opción.")
                    
                )
            )
        ),


def vista_pagos_administrador_efectivo() -> rx.Component:
    return rx.text("vista_pagos_administrador_efectivo")
def vista_pagos_administrador_electronico() -> rx.Component:
    return rx.flex(
                rx.video(url=rx.get_upload_url("./gat_p.mp4"),width="240px",height="426px"),
                rx.image(src=rx.get_upload_url("./212.webp"),width="240px",height="426px"),
                
                #rx.image(src="/gif_1.gif",height="426px",border_radius="15px,50px"),
                spacing="6",
                width="100%",
                flex_direction=["column", "column", "column", "row"],
            ),
    