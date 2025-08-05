from pydantic import BaseModel, Field
from typing import List

class IniciarUtilizacaoInputDTO(BaseModel):
    cliente_id: int
    console_id: int
    acessorio_ids: List[int] = []