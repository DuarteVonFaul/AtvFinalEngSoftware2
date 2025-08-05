from . import *

class IConsoleRepository(ABC):
    @abstractmethod
    def salvar(self, console: Console) -> Console: pass
    @abstractmethod
    def buscar_por_id(self, id: int) -> Optional[Console]: pass