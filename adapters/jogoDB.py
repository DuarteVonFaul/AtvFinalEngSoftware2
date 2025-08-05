from . import *

class JogoDB(Base):
    __tablename__ = "jogos"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, index=True)