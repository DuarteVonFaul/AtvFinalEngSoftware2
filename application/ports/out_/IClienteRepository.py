from . import *

class IClienteRepository(ABC):
    @abstractmethod
    def salvar(self, cliente: Cliente) -> Cliente:
        pass

    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[Cliente]:
        pass