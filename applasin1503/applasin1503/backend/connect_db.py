from sqlmodel import create_engine

def connect():
    #print("intentando conectar")
    engine = create_engine("postgresql://postgres:abc123@localhost:5432/db_1109")
    #engine = create_engine("postgresql://postgres:abc@localhost:5432/db_lasin")
    #print("se ha conectado sin excepciones...")
    return engine