import datetime
from ...ports.in_.IFinalizarUtilizacaoUseCase import IFinalizarUtilizacaoUseCase
from ...ports.out_.IUtilizacaoRepository import IUtilizacaoRepository
from application.core.domain.utilizacaoConsole import UtilizacaoConsole

class FinalizarUtilizacaoUseCase(IFinalizarUtilizacaoUseCase):
    def __init__(self, utilizacao_repository: IUtilizacaoRepository):
        self.utilizacao_repository = utilizacao_repository

    def executar(self, utilizacao_id: int) -> UtilizacaoConsole:
        utilizacao_ativa = self.utilizacao_repository.buscar_por_id(utilizacao_id)
        if not utilizacao_ativa:
            raise Exception(f"Nenhuma utilização com o ID {utilizacao_id} foi encontrada.")

        utilizacao_ativa.finalizar(datetime.datetime.now())

        utilizacao_finalizada = self.utilizacao_repository.atualizar(utilizacao_ativa)
        utilizacao_finalizada.valor_final = utilizacao_ativa.valor_final
        return utilizacao_finalizada