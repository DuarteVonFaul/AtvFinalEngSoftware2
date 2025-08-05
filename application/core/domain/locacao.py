import datetime
from decimal import Decimal
from typing import List
from application.core.domain.cliente import Cliente
from application.core.domain.itemLocacao import ItemLocacao

class Locacao:
    def __init__(self, id: int, cliente: Cliente, itens: List[ItemLocacao], data: datetime.date = None):
        if not itens:
            raise ValueError("A locação deve ter no mínimo um item.")
        self.id = id
        self.cliente = cliente
        self.itens = itens
        self.data = data or datetime.date.today()
        self.custo_total = self._calcular_custo_total()

    def _calcular_custo_total(self) -> Decimal:
        return sum(item.calcular_subtotal() for item in self.itens)