from sqlmodel import Session, create_engine

DATABASE_URL = "postgresql://postgres:abc123@localhost:5432/password_recovery"
engine = create_engine(DATABASE_URL)

def get_session():
    with Session(engine) as session:
        yield session