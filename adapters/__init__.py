from sqlalchemy import (
    Column, Integer, String, Date, DateTime, Numeric, ForeignKey, Table
)
from sqlalchemy.orm import relationship
from .db.database import Base 


utilizacao_acessorios_association = Table(
    'utilizacao_acessorios', Base.metadata,
    Column('utilizacao_id', Integer, ForeignKey('utilizacoes_console.id'), primary_key=True),
    Column('acessorio_id', Integer, ForeignKey('acessorios.id'), primary_key=True)
)

console_acessorios_association = Table(
    'console_acessorios', Base.metadata,
    Column('console_id', Integer, ForeignKey('consoles.id'), primary_key=True),
    Column('acessorio_id', Integer, ForeignKey('acessorios.id'), primary_key=True)
)