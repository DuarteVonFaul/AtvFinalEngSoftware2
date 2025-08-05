from . import *

class ItemLocacaoDB(Base):
    __tablename__ = "itens_locacao"

    id = Column(Integer, primary_key=True, index=True)
    dias = Column(Integer)
    quantidade = Column(Integer)

    locacao_id = Column(Integer, ForeignKey("locacoes.id"))
    jogo_plataforma_id = Column(Integer, ForeignKey("jogo_plataforma.id"))


    locacao = relationship("LocacaoDB", back_populates="itens")