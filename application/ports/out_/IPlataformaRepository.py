from . import *

class IPlataformaRepository(ABC):
    @abstractmethod
    def salvar(self, plataforma: Plataforma) -> Plataforma: pass
    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[Plataforma]: pass