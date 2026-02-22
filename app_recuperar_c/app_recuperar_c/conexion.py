from rxconfig import config
from sqlmodel import SQLModel, create_engine

engine = create_engine(config.db_url)