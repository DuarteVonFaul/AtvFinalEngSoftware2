from . import *


class ICriarEntidadeUseCase(ABC):
    @abstractmethod
    def executar(self, dados: Dict) -> object: pass