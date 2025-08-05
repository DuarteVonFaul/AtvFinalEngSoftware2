import datetime
from typing import List
from application.core.domain.utilizacaoConsole import UtilizacaoConsole
from ...ports.in_.IIniciarUtilizacaoUseCase import IIniciarUtilizacaoUseCase
from ...ports.out_.IUtilizacaoRepository import IUtilizacaoRepository
from ...ports.out_.IClienteRepository import IClienteRepository
from ...ports.out_.IConsoleRepository import IConsoleRepository
from ...ports.out_.IAcessorioRepository import IAcessorioRepository

class IniciarUtilizacaoUseCase(IIniciarUtilizacaoUseCase):
    def __init__(
        self,
        utilizacao_repo: IUtilizacaoRepository,
        cliente_repo: IClienteRepository,
        console_repo: IConsoleRepository,
        acessorio_repo: IAcessorioRepository
    ):
        self.utilizacao_repo = utilizacao_repo
        self.cliente_repo = cliente_repo
        self.console_repo = console_repo
        self.acessorio_repo = acessorio_repo

    def executar(self, cliente_id: int, console_id: int, acessorio_ids: List[int]) -> UtilizacaoConsole:

        cliente = self.cliente_repo.buscar_por_id(cliente_id)
        if not cliente:
            raise Exception(f"Cliente com ID {cliente_id} não encontrado.")

        console = self.console_repo.buscar_por_id(console_id)
        if not console:
            raise Exception(f"Console com ID {console_id} não encontrado.")
            
        acessorios = self.acessorio_repo.buscar_por_ids(acessorio_ids,console_id)
        if len(acessorios) != len(acessorio_ids):
            raise Exception("Um ou mais acessórios não foram encontrados.")


        nova_utilizacao = UtilizacaoConsole(
            id=0, 
            cliente=cliente,
            console=console,
            acessorios=acessorios,
            inicio=datetime.datetime.now(),
            fim=None 
        )

        return self.utilizacao_repo.salvar(nova_utilizacao)