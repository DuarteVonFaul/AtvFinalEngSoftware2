from pydantic import BaseModel, Field

class ClienteOutputVO(BaseModel):
    id: int
    nome: str
    email: str
    telefone: str

    class Config:
        orm_mode = True