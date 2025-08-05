from pydantic import BaseModel, Field

class ClienteInputDTO(BaseModel):
    nome: str = Field(..., min_length=3)
    email: str
    telefone: str
    senha: str = Field(..., min_length=6)