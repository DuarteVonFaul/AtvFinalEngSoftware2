from decimal import Decimal
from application.core.domain.jogoPlataforma import JogoPlataforma

class ItemLocacao:
    def __init__(self, jogo_plataforma: JogoPlataforma, dias: int):
        if dias <= 0:
            raise ValueError("A locação deve ser por no mínimo 1 dia.")
        self.jogo_plataforma = jogo_plataforma
        self.dias = dias

    def calcular_subtotal(self) -> Decimal:
        return self.jogo_plataforma.preco_diario * self.dias