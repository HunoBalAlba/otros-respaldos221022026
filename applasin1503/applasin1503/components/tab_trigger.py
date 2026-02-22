import reflex as rx

def _tabs_trigger(text: str, icon: str, value: str):
    return rx.tabs.trigger(
        rx.hstack(
        #rx.hstack(
            rx.icon(icon, size=24),
            #rx.icon(icon, size=24),
            rx.heading(text, size="5"),
            #rx.heading(text, size="5"),
            spacing="2",
            align="center",
            width="100%",
        ),
        value=value,
    )
