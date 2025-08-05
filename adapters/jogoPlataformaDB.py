from . import *


class JogoPlataformaDB(Base):
    __tablename__ = "jogo_plataforma"

    id = Column(Integer, primary_key=True, index=True)
    preco_diario = Column(Numeric(10, 2)) 
    
    jogo_id = Column(Integer, ForeignKey("jogos.id"))
    plataforma_id = Column(Integer, ForeignKey("plataformas.id"))