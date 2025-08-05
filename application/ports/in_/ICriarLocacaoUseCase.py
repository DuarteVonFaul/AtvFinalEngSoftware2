from . import *

class ICriarLocacaoUseCase(ABC):
    @abstractmethod
    def executar(self, cliente_id: int, itens_locacao: List[Dict]) -> Locacao: pass
