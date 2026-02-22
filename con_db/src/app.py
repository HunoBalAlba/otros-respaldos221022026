from connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc

from person_model import Persona

def create_un_registro():
    engine=connect()
    with Session(engine) as session:

        statement = select(Persona)  
        results = session.exec(statement)  
        print("vamos bien")
        for hero in results:  
            print(hero)  
    

def main():
    create_un_registro()


if __name__ == "__main__":
    main()