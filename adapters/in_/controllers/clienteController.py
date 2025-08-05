from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from adapters.in_.DTO.ClienteInputDTO import ClienteInputDTO
from adapters.in_.VO.ClienteOutputVO import ClienteOutputVO

from application.core.usecase.ClienteUseCase import (
    ClienteUseCase 
)
from application.ports.in_.IClienteUseCase import IClienteUseCase
from application.ports.out_.IClienteRepository import IClienteRepository
from adapters.out_.repositories.SQLiteClienteRepository import SQLiteClienteRepository


def resoucer(db):
    router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
    )

    repository = SQLiteClienteRepository(db)


    @router.post("/", response_model=ClienteOutputVO, status_code=status.HTTP_201_CREATED)
    def criar_cliente(
        cliente_input: ClienteInputDTO,
    ):
    
        try:
            from application.core.domain.cliente import Cliente
            novo_cliente_domain = Cliente(0, cliente_input.nome, cliente_input.email, cliente_input.telefone)
            cliente_salvo = repository.salvar(novo_cliente_domain, cliente_input.senha)
            return cliente_salvo
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


    @router.get("/{cliente_id}", response_model=ClienteOutputVO)
    def buscar_cliente_por_id(
        cliente_id: int
    ):
        
        cliente = repository.buscar_por_id(cliente_id)
        if not cliente:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado")
        return cliente

    return router


