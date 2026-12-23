from sqlmodel import SQLModel, Session, create_engine

DATABASE_URL = "sqlite:///arcanine.db"

engine = create_engine(DATABASE_URL, echo=True)
#this echo shows simply the SQL query in the command line  

def create_tables():
    """Create all tables defined by the SQLModel Class"""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Dependency that provides database session per request"""
    with Session(engine) as session:
        yield session

