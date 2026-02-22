import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    JWT_SECRET = os.getenv("JWT_SECRET_KEY")
    JWT_ALG = os.getenv("JWT_ALGORITHM")
    JWT_EXPIRE = int(os.getenv("JWT_EXPIRE_MINUTES"))

settings = Settings()