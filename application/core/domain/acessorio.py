from decimal import Decimal

class Acessorio:
    def __init__(self, id: int, nome: str):
        if not nome:
            raise ValueError("O nome do acessório é obrigatório.")
        self.id = id
        self.nome = nome