from . import *

class LocacaoDB(Base):
    __tablename__ = "locacoes"

    id = Column(Integer, primary_key=True, index=True)
    data = Column(Date)
    
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    
    cliente = relationship("ClienteDB", back_populates="locacoes")
    itens = relationship("ItemLocacaoDB", back_populates="locacao", cascade="all, delete-orphan")