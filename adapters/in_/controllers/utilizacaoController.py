from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from typing import List

from application.core.usecase.IniciarUtilizacaoUseCase import IniciarUtilizacaoUseCase
from application.core.usecase.FinalizarUtilizacaoUseCase import FinalizarUtilizacaoUseCase


from adapters.out_.repositories.SQLiteUtilizacaoRepository import SQLiteUtilizacaoRepository
from adapters.out_.repositories.SQLiteClienteRepository import SQLiteClienteRepository
from adapters.out_.repositories.SQLiteAcessorioRepository import SQLiteAcessorioRepository
from adapters.out_.repositories.SQLiteConsoleRepository import SQLiteConsoleRepository

from adapters.in_.DTO.IniciarUtilizacaoInputDTO import IniciarUtilizacaoInputDTO
from adapters.in_.VO.UtilizacaoOutputVO import UtilizacaoOutputVO


def resoucer(db):
    router = APIRouter(
        prefix="/utilizacoes",
        tags=["Sessão de Uso de Consoles"]
    )

    inicializarUseCase = IniciarUtilizacaoUseCase(
            utilizacao_repo=SQLiteUtilizacaoRepository(db),
            cliente_repo=SQLiteClienteRepository(db),
            console_repo=SQLiteConsoleRepository(db),
            acessorio_repo=SQLiteAcessorioRepository(db)
        )
    finalizarUseCase = FinalizarUtilizacaoUseCase(
            utilizacao_repository=SQLiteUtilizacaoRepository(db)
        )


    @router.post("/iniciar", response_model=UtilizacaoOutputVO, status_code=status.HTTP_201_CREATED)
    def iniciar_sessao(
        input_data: IniciarUtilizacaoInputDTO,
    ):
        try:
            utilizacao = inicializarUseCase.executar(
                cliente_id=input_data.cliente_id,
                console_id=input_data.console_id,
                acessorio_ids=input_data.acessorio_ids
            )
            return utilizacao
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


    @router.post("/{utilizacao_id}/finalizar", response_model=UtilizacaoOutputVO)
    def finalizar_sessao(
        utilizacao_id: int,
    ):
        try:
            utilizacao = finalizarUseCase.executar(utilizacao_id=utilizacao_id)
            return utilizacao
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    
    return router