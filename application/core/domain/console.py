from decimal import Decimal

class Console:
    def __init__(self, id: int, nome: str, preco_por_hora: Decimal):
        if not nome:
            raise ValueError("O nome do console é obrigatório.")
        if preco_por_hora < 0:
            raise ValueError("O preço por hora não pode ser negativo.")
        self.id = id
        self.nome = nome
        self.preco_por_hora = preco_por_hora