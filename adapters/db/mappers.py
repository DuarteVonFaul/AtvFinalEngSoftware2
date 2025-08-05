from application.core.domain import cliente, jogo, plataforma, console, acessorio, utilizacaoConsole,  jogoPlataforma
from .. import clienteDB, acessorioDB, consoleDB, jogoDB, jogoPlataformaDB, plataformaDB, utilizacaoDoConsolePeloClienteDB

def map_to_cliente_entity(db_obj: clienteDB.ClienteDB) -> cliente.Cliente:
    return cliente.Cliente(
        id=db_obj.id,
        nome=db_obj.nome,
        email=db_obj.email,
        telefone=db_obj.telefone,
    )

def map_to_jogo_entity(db_obj: jogoDB.JogoDB) -> jogo.Jogo:
    return jogo.Jogo(id=db_obj.id, titulo=db_obj.titulo)

def map_to_plataforma_entity(db_obj: plataformaDB.PlataformaDB) -> plataforma.Plataforma:
    return plataforma.Plataforma(id=db_obj.id, nome=db_obj.nome)

def map_to_console_entity(db_obj: consoleDB.ConsoleDB) -> console.Console:
    return console.Console(id=db_obj.id, nome=db_obj.nome, preco_por_hora=db_obj.preco_por_hora)
    
def map_to_acessorio_entity(db_obj: acessorioDB.AcessorioDB) -> acessorio.Acessorio:
    # Supondo que Acessorio de domínio também tenha preco_diario
    return acessorio.Acessorio(id=db_obj.id, nome=db_obj.nome, preco_diario=getattr(db_obj, 'preco_diario', 0))

def map_to_jogo_plataforma_entity(db_obj: jogoPlataformaDB.JogoPlataformaDB) -> jogoPlataforma.JogoPlataforma:
    return jogoPlataforma.JogoPlataforma(
        id=db_obj.id,
        jogo=map_to_jogo_entity(db_obj.jogo),
        plataforma=map_to_plataforma_entity(db_obj.plataforma),
        preco_diario=db_obj.preco_diario
    )

def map_to_utilizacao_entity(db_obj: utilizacaoDoConsolePeloClienteDB.UtilizacaoDoConsolePeloClienteDB) -> utilizacaoConsole.UtilizacaoConsole:
    return utilizacaoConsole.UtilizacaoConsole(
        id=db_obj.id,
        cliente=map_to_cliente_entity(db_obj.cliente),
        console=map_to_console_entity(db_obj.console),
        acessorios=[map_to_acessorio_entity(ac) for ac in db_obj.acessorios],
        inicio=db_obj.inicio,
        fim=db_obj.fim
    )