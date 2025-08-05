from pydantic import BaseModel

class UtilizacaoOutputVO(BaseModel):
    id: int
    # ... outros campos que você queira exibir
    class Config:
        orm_mode = True