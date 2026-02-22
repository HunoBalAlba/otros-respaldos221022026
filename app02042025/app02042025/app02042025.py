import reflex as rx
from dotenv import load_dotenv
import os

from .pages.auth import registro
from .pages import home

load_dotenv()

class Config(rx.Config):
    pass

config = Config(
    app_name="mi_proyecto",
    db_url=os.getenv("DATABASE_URL"),
)

app = rx.App(config=config)
app.add_page(registro, route="/registro")
app.add_page(home, route="/home")
app.compile()