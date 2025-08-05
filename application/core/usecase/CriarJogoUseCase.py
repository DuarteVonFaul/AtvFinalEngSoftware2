from typing import Dict
from application.core.domain.jogo import Jogo
from ...ports.in_.ICriarEntidadeUseCase import ICriarEntidadeUseCase
from ...ports.out_.IJogoRepository import IJogoRepository

class CriarJogoUseCase(ICriarEntidadeUseCase):
    def __init__(self, repository: IJogoRepository):
        self.repository = repository

    def executar(self, dados: Dict) -> Jogo:
        novo_jogo = Jogo(id=0, **dados)
        return self.repository.salvar(novo_jogo)