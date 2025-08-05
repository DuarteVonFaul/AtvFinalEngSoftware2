from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "sqlite:///./locadora.db"

Base = declarative_base()

class DataBase:

    def __init__(self, connection='sqlite:///database.db'):
        self.engine = create_engine(connection, echo=True)  # echo=True para ver o SQL gerado
        self.SessionLocal = sessionmaker(bind=self.engine, expire_on_commit=False)

    def mySession(self):
        return self.SessionLocal()
    
    def created_database(self):
        Base.metadata.create_all(self.engine)
    


database = DataBase()

