import reflex as rx
from datetime import datetime, timedelta
import asyncio
import math
from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv()

# Obtener el tiempo desde las variables de entorno
TIMER_SECONDS = int(os.getenv('TIMER_SECONDS', '59'))

class TimerState(rx.State):
    """El estado del cronómetro."""
    time_remaining: timedelta = timedelta(seconds=TIMER_SECONDS)
    is_running: bool = False
    _task_running: bool = False
    total_time: int = TIMER_SECONDS
    
    @rx.var
    def progress_value(self) -> int:
        return math.ceil((self.time_remaining.total_seconds() / self.total_time) * 100)
    
    @rx.var
    def format_time(self) -> str:
        seconds = int(self.time_remaining.total_seconds())
        return f"{seconds:02d}"
    
    @rx.var
    def progress_color(self) -> str:
        percentage = self.progress_value
        if percentage > 60:
            return "green"
        elif percentage > 30:
            return "yellow"
        return "red"

    @rx.event(background=True)
    async def update_timer(self):
        async with self:
            if self.is_running:
                self._task_running = True
            
        while True:
            async with self:
                if not self.is_running or self.time_remaining.total_seconds() <= 0:
                    self._task_running = False
                    if self.time_remaining.total_seconds() <= 0:
                        yield rx.toast.warning("¡Tiempo terminado!")
                    return
                
                self.time_remaining -= timedelta(seconds=1)
            await asyncio.sleep(1)
    
    @rx.event
    async def start_timer(self):
        if not self.is_running:
            self.is_running = True
            return TimerState.update_timer
    
    @rx.event
    def pause_timer(self):
        self.is_running = False
    
    @rx.event
    def reset_timer(self):
        self.is_running = False
        self.time_remaining = timedelta(seconds=TIMER_SECONDS)

def timer_display():
    return rx.vstack(
        rx.cond(
            ~TimerState.is_running,
            rx.fragment(
                rx.button(
                    f"Enviar codigo",
                    variant="outline",
                    on_click=TimerState.start_timer
                ),
            ),
            rx.fragment(
                rx.button(
                    f"Enviar codigo({TimerState.format_time}s)",
                    variant="outline",
                    disabled=True,
                ),
                rx.progress(
                    value=TimerState.progress_value,
                    color_scheme=TimerState.progress_color,
                    width="100%",
                    height="5px",
                ),
            )
        ),
        rx.hstack(
            rx.button(
                "Iniciar",
                on_click=TimerState.start_timer,
                disabled=TimerState.is_running,
                color_scheme="green",
            ),
            rx.button(
                "Pausar",
                on_click=TimerState.pause_timer,
                disabled=~TimerState.is_running,
                color_scheme="yellow",
            ),
            rx.button(
                "Reiniciar", 
                on_click=TimerState.reset_timer,
                color_scheme="red",
            ),
        ),
        spacing="4",
        padding="2em",
        border="1px solid",
        border_color="accent",
        border_radius="lg",
        width="400px",
    )

@rx.page(route="/")
def index():
    return rx.center(
        rx.vstack(
            rx.heading("Cronómetro", size="3"),
            timer_display(),
            padding="2em",
        )
    )

app = rx.App()