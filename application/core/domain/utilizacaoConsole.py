import datetime
import math
from decimal import Decimal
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
        fim: Optional[datetime.datetime] = None,
        valor_final: Optional[float] = None
    ):
        if not cliente or not console:
            raise ValueError("Cliente e Console são obrigatórios para iniciar uma utilização.")
            
        self.id = id
        self.cliente = cliente
        self.console = console
        self.acessorios = acessorios
        self.inicio = inicio
        self.fim = fim
        self.valor_final = valor_final

    def esta_finalizada(self) -> bool:
        return self.fim is not None
    
    def _calcular_valor_final(self) -> Decimal:
        """
        NOVO MÉTODO PRIVADO: Calcula o valor final com base na duração.
        Esta é a implementação da regra de negócio de cobrança.
        """
        if not self.esta_finalizada():
            return Decimal("0.0")

        duracao = self.fim - self.inicio

        duracao_em_horas = duracao.total_seconds() / 3600

        horas_a_cobrar = math.ceil(duracao_em_horas)
        
        valor_calculado = Decimal(horas_a_cobrar) * self.console.preco_por_hora
        
        return valor_calculado

    def finalizar(self, hora_final: datetime.datetime):
        if self.esta_finalizada():
            raise Exception("Esta utilização já foi finalizada e não pode ser alterada.")
        
        if hora_final < self.inicio:
            raise ValueError("A hora de finalização não pode ser anterior à hora de início.")
        
        self.fim = hora_final

        self.valor_final = self._calcular_valor_final()
        print(f"VALOR FINAL AQUI: {self.valor_final}")