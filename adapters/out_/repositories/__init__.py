from sqlalchemy.orm import Session, joinedload
from typing import Optional, List


from application.core.domain import cliente, jogo, plataforma, console, acessorio, locacao, utilizacaoConsole, itemLocacao, jogoPlataforma

from application.ports.out_.IAcessorioRepository import IAcessorioRepository
from application.ports.out_.IClienteRepository import IClienteRepository
from application.ports.out_.IConsoleRepository import IConsoleRepository
from application.ports.out_.IJogoRepository import IJogoRepository
from application.ports.out_.ILocacaoRepository import ILocacaoRepository
from application.ports.out_.IPlataformaRepository import IPlataformaRepository
from application.ports.out_.IUtilizacaoRepository import IUtilizacaoRepository

from adapters.db.mappers import *
from adapters.clienteDB import ClienteDB
from adapters.acessorioDB import AcessorioDB
from adapters.consoleDB import ConsoleDB
from adapters.itemLocacaoDB import ItemLocacaoDB
from adapters.jogoDB import JogoDB
from adapters.jogoPlataformaDB import JogoPlataformaDB
from adapters.locacaoDB import LocacaoDB
from adapters.plataformaDB import PlataformaDB
from adapters.utilizacaoDoConsolePeloClienteDB import UtilizacaoDoConsolePeloClienteDB