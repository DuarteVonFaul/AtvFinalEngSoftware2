class Plataforma:
    def __init__(self, id: int, nome: str):
        if not nome:
            raise ValueError("O nome da plataforma é obrigatório.")
        self.id = id
        self.nome = nome