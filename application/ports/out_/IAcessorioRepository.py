from . import *

class IAcessorioRepository(ABC):
    @abstractmethod
    def salvar(self, acessorio: Acessorio) -> Acessorio: pass
    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[Acessorio]: pass