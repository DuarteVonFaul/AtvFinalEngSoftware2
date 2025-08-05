from typing import List, Dict
from application.core.domain.locacao import Locacao, ItemLocacao
from ...ports.in_.ICriarLocacaoUseCase import ICriarLocacaoUseCase
from ...ports.out_.ILocacaoRepository import ILocacaoRepository
from ...ports.out_.IClienteRepository import IClienteRepository

class CriarLocacaoUseCase(ICriarLocacaoUseCase):
    def __init__(
        self,
        locacao_repository: ILocacaoRepository,
        cliente_repository: IClienteRepository
    ):
        self.locacao_repository = locacao_repository
        self.cliente_repository = cliente_repository

    def executar(self, cliente_id: int, itens_locacao: List[Dict]) -> Locacao:
        cliente = self.cliente_repository.buscar_por_id(cliente_id)
        if not cliente:
            raise Exception("Cliente não encontrado")

        itens_para_locar = []
        for item_data in itens_locacao:
            jogo_plataforma = self.locacao_repository.buscar_jogo_plataforma_por_id(item_data['jogo_plataforma_id'])
            if not jogo_plataforma:
                raise Exception(f"Jogo/Plataforma com ID {item_data['jogo_plataforma_id']} não encontrado")
            
            item = ItemLocacao(jogo_plataforma=jogo_plataforma, dias=item_data['dias'])
            itens_para_locar.append(item)
        nova_locacao = Locacao(id=0, cliente=cliente, itens=itens_para_locar)
        
        return self.locacao_repository.salvar(nova_locacao)