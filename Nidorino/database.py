from sqlmodel import SQLModel, create_engine, Session

DATABASE_URL = "sqlite:///nidorino.db"

engine = create_engine(DATABASE_URL, echo=True)

def create_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    """Provides a new database session"""
    with Session(engine) as session:
        yield session
# this yield the session when you ask it and these are 3 basic methods 
