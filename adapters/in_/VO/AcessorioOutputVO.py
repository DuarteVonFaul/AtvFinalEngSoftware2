from pydantic import BaseModel

class AcessorioOutputVO(BaseModel):
    nome: str 

    class Config:
        orm_mode = True