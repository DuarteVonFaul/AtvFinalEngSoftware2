from . import *

class IJogoRepository(ABC):
    @abstractmethod
    def salvar(self, jogo: Jogo) -> Jogo: pass
    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[Jogo]: pass