import reflex as rx
import reflex as rx

def password_requirements() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.heading("Requisitos de la contraseña:", size="3"),
            rx.list(
                rx.list_item("Mínimo 8 caracteres"),
                rx.list_item("Al menos una letra mayúscula"),
                rx.list_item("Al menos una letra minúscula"),
                rx.list_item("Al menos un número"),
                rx.list_item("Al menos un carácter especial"),
            ),
        ),
        bg="gray.50",
        p="4",
        border_radius="md",
    )

def timer_component(seconds: rx.Var) -> rx.Component:
    """Componente del temporizador."""
    minutes = seconds // 60
    remaining_seconds = seconds % 60
    
    formatted_minutes = rx.cond(
        minutes < 10,
        f"0{minutes}",
        str(minutes)
    )
    
    formatted_seconds = rx.cond(
        remaining_seconds < 10,
        f"0{remaining_seconds}",
        str(remaining_seconds)
    )
    
    return rx.text(
        f"Tiempo restante: {formatted_minutes}:{formatted_seconds}",
        color="gray.500",
    )