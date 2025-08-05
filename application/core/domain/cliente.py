

class Cliente:
    def __init__(self, id: int, nome: str, email: str, telefone: str):
        if not nome or len(nome) < 3:
            raise ValueError("O nome do cliente é obrigatório e deve ter no mínimo 3 caracteres.")
        if "@" not in email:
            raise ValueError("Email inválido.")
            
        self.id = id
        self.nome = nome
        self.email = email
        self.telefone = telefone

    def atualizar_contato(self, email: str, telefone: str):
        self.email = email
        self.telefone = telefone