from application.core.domain.cliente import Cliente
from ...ports.in_.IClienteUseCase import IClienteUseCase
from ...ports.out_.IClienteRepository import IClienteRepository

class ClienteUseCase(IClienteUseCase):
    def __init__(self, cliente_repository: IClienteRepository):
        self.cliente_repository = cliente_repository

    def criar_cliente(self, nome: str, email: str, telefone: str) -> Cliente:
        novo_cliente = Cliente(id=0, nome=nome, email=email, telefone=telefone)
        
        cliente_salvo = self.cliente_repository.salvar(novo_cliente)
        
        return cliente_salvo