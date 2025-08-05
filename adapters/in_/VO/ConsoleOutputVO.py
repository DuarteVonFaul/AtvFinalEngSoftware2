from pydantic import BaseModel

class ConsoleOutputVO(BaseModel):
    nome: str 

    class Config:
        orm_mode = True