class Jogo:
    def __init__(self, id: int, titulo: str):
        if not titulo:
            raise ValueError("O título do jogo é obrigatório.")
        self.id = id
        self.titulo = titulo