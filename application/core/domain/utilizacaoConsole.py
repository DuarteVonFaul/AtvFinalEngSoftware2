import datetime
from typing import List, Optional


from application.core.domain.cliente import Cliente
from application.core.domain.console import Console
from application.core.domain.acessorio import Acessorio

class UtilizacaoConsole:

    def __init__(
        self, 
        id: int, 
        cliente: Cliente, 
        console: Console, 
        acessorios: List[Acessorio], 
        inicio: datetime.datetime, 
        fim: Optional[datetime.datetime] = None
    ):
        if not cliente or not console:
            raise ValueError("Cliente e Console são obrigatórios para iniciar uma utilização.")
            
        self.id = id
        self.cliente = cliente
        self.console = console
        self.acessorios = acessorios
        self.inicio = inicio
        self.fim = fim

    def esta_finalizada(self) -> bool:
        return self.fim is not None

    def finalizar(self, hora_final: datetime.datetime):
        if self.esta_finalizada():
            raise Exception("Esta utilização já foi finalizada e não pode ser alterada.")
        
        if hora_final < self.inicio:
            raise ValueError("A hora de finalização não pode ser anterior à hora de início.")
        
        self.fim = hora_final