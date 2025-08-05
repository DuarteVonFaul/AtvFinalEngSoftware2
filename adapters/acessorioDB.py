from . import *



class AcessorioDB(Base):
    __tablename__ = "acessorios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)

    consoles_compativeis = relationship(
        "ConsoleDB",
        secondary=console_acessorios_association, # <--- CORRIGIDO
        back_populates="acessorios_compativeis"
    )

    utilizacoes = relationship(
        "UtilizacaoDoConsolePeloClienteDB",
        secondary=utilizacao_acessorios_association,
        back_populates="acessorios"
    )