from . import *

class ClienteDB(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    telefone = Column(String)
    senha = Column(String) 

    locacoes = relationship("LocacaoDB", back_populates="cliente")
    utilizacoes_console = relationship("UtilizacaoDoConsolePeloClienteDB", back_populates="cliente")