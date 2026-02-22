# import reflex as rx
# from ..statee import TimerState

# def timer_display():
#     return rx.vstack(
#         rx.heading(
#             f"{TimerState.time_remaining}", # Mostramos el tiempo directamente
#             size="3",
#             color="accent",
#         ),
#         rx.hstack(
#             rx.button(
#                 "Iniciar",
#                 on_click=TimerState.start_timer,
#                 is_disabled=TimerState.is_running,
#                 color_scheme="green",
#             ),
#             rx.button(
#                 "Pausar",
#                 on_click=TimerState.pause_timer,
#                 is_disabled=~TimerState.is_running,
#                 color_scheme="yellow",
#             ),
#             rx.button(
#                 "Reiniciar", 
#                 on_click=TimerState.reset_timer,
#                 color_scheme="red",
#             ),
#         ),
#         spacing="4",
#         padding="2em",
#         border="1px solid",
#         border_color="accent",
#         border_radius="lg",
#     )

