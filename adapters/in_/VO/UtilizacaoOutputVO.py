from pydantic import BaseModel
from typing import List, Optional

import datetime

from .ConsoleOutputVO import ConsoleOutputVO
from .AcessorioOutputVO import AcessorioOutputVO
from .ClienteOutputVO import ClienteOutputVO

class UtilizacaoOutputVO(BaseModel):
    id: int
    inicio: datetime.datetime
    fim: Optional[datetime.datetime] = None
    valor_final : Optional[float] = 0
    console: ConsoleOutputVO
    
    cliente: ClienteOutputVO

    acessorios: List[AcessorioOutputVO]

    class Config:
        orm_mode = True