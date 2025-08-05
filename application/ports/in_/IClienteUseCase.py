from abc import ABC, abstractmethod
from application.core.domain.cliente import Cliente

class IClienteUseCase(ABC):
    @abstractmethod
    def criar_cliente(self, nome: str, email: str, telefone: str) -> Cliente:
        pass