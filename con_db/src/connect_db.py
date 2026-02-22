from sqlmodel import create_engine
#import psycopg2




def connect():
    #print("intentando conectar")
    engine = create_engine("postgresql://postgres:abc123@localhost:5432/my_db")
    #engine = create_engine("postgresql://postgres:abc@localhost:5432/db_lasin")
    #print("se ha conectado sin excepciones...")
    return engine