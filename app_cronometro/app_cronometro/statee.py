# import reflex as rx
# from datetime import datetime, timedelta
# import asyncio

# class TimerState(rx.State):
#     """El estado del cronómetro."""
#     time_remaining: timedelta = timedelta(minutes=5)
#     is_running: bool = False
#     _task_running: bool = False  # Variable de control interna
    
#     @rx.event(background=True)
#     async def update_timer(self):
#         """Actualiza el cronómetro cada segundo."""
#         async with self:
#             if self.is_running:
#                 self._task_running = True
            
#         while True:
#             async with self:
#                 if not self.is_running or self.time_remaining.total_seconds() <= 0:
#                     self._task_running = False
#                     if self.time_remaining.total_seconds() <= 0:
#                         yield rx.toast("¡Tiempo terminado!", status="error")
#                     return
                
#                 self.time_remaining -= timedelta(seconds=1)
#             await asyncio.sleep(1)
    
#     @rx.event
#     async def start_timer(self):
#         """Inicia el cronómetro."""
#         if not self.is_running:
#             self.is_running = True
#             return TimerState.update_timer
    
#     @rx.event
#     def pause_timer(self):
#         """Pausa el cronómetro."""
#         self.is_running = False
    
#     @rx.event
#     def reset_timer(self):
#         """Reinicia el cronómetro."""
#         self.is_running = False
#         self.time_remaining = timedelta(minutes=5)
