from . import *


class IFinalizarUtilizacaoUseCase(ABC):
    @abstractmethod
    def executar(self, utilizacao_id: int) -> UtilizacaoConsole:
        pass