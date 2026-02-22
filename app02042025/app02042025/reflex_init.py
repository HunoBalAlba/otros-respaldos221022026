# import reflex as rx
# import os
# from dotenv import load_dotenv

# # Cargar variables de entorno (para PostgreSQL)
# load_dotenv()

# class Config(rx.Config):
#     pass

# config = Config(
#     app_name="mi_proyecto",
#     db_url=os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/db_reflex"),
# )

# app = rx.App(config=config)
# app.compile()