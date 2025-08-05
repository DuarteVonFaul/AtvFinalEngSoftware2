from . import *

class UtilizacaoDoConsolePeloClienteDB(Base):
    __tablename__ = "utilizacoes_console"

    id = Column(Integer, primary_key=True, index=True)
    inicio = Column(DateTime)
    fim = Column(DateTime, nullable=True) 

    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    console_id = Column(Integer, ForeignKey("consoles.id"))
    
    cliente = relationship("ClienteDB", back_populates="utilizacoes_console")
    console = relationship("ConsoleDB", back_populates="utilizacoes")

    acessorios = relationship(
        "AcessorioDB",
        secondary=utilizacao_acessorios_association,
        back_populates="utilizacoes"
    )