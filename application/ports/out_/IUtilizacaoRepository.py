from . import *

class IUtilizacaoRepository(ABC):
    @abstractmethod
    def salvar(self, utilizacao: UtilizacaoConsole) -> UtilizacaoConsole:
        pass
    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[UtilizacaoConsole]:
        pass
    
    @abstractmethod
    def atualizar(self, utilizacao: UtilizacaoConsole) -> UtilizacaoConsole:
        pass