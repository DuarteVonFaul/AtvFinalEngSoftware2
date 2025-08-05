from decimal import Decimal
from application.core.domain.jogo import Jogo
from application.core.domain.plataforma import Plataforma

class JogoPlataforma:
    def __init__(self, id: int, jogo:Jogo, plataforma:Plataforma, preco_diario: Decimal):
        self.id = id
        self.jogo = jogo
        self.plataforma = plataforma
        self.preco_diario = preco_diario