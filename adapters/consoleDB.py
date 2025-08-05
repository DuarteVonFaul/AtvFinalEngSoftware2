from . import *

class ConsoleDB(Base):
    __tablename__ = "consoles"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    preco_por_hora = Column(Numeric(10, 2))

    acessorios_compativeis = relationship(
        "AcessorioDB",
        secondary=console_acessorios_association, # <--- CORRIGIDO
        back_populates="consoles_compativeis"
    )

    utilizacoes = relationship(
        "UtilizacaoDoConsolePeloClienteDB",
        back_populates="console" # <--- CORRIGIDO
    )
