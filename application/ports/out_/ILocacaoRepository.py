from . import *

class ILocacaoRepository(ABC):
    @abstractmethod
    def salvar(self, locacao: Locacao) -> Locacao: pass

    @abstractmethod
    def buscar_jogo_plataforma_por_id(self, id: int) -> Optional[JogoPlataforma]: pass