from . import *

class PlataformaDB(Base):
    __tablename__ = "plataformas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, unique=True, index=True)