from . import *

class IIniciarUtilizacaoUseCase(ABC):
    @abstractmethod
    def executar(self, cliente_id: int, console_id: int, acessorio_ids: List[int]) -> UtilizacaoConsole:
        pass