from . import * 


class SQLiteUtilizacaoRepository(IUtilizacaoRepository):
    def __init__(self, db_session: Session):
        self.db = db_session

    def salvar(self, utilizacao_entity: utilizacaoConsole.UtilizacaoConsole) -> utilizacaoConsole.UtilizacaoConsole:
        ids_acessorios = [ac.id for ac in utilizacao_entity.acessorios]
        acessorios_db = self.db.query(AcessorioDB).filter(AcessorioDB.id.in_(ids_acessorios)).all()

        utilizacao_db = UtilizacaoDoConsolePeloClienteDB(
            cliente_id=utilizacao_entity.cliente.id,
            console_id=utilizacao_entity.console.id,
            inicio=utilizacao_entity.inicio,
            fim=utilizacao_entity.fim,
            acessorios=acessorios_db
        )
        self.db.add(utilizacao_db)
        self.db.commit()
        self.db.refresh(utilizacao_db)
        return map_to_utilizacao_entity(utilizacao_db)

    def buscar_por_id(self, id: int) -> Optional[utilizacaoConsole.UtilizacaoConsole]:
        utilizacao_db = self.db.query(UtilizacaoDoConsolePeloClienteDB).options(
            joinedload(UtilizacaoDoConsolePeloClienteDB.acessorios)
        ).filter(UtilizacaoDoConsolePeloClienteDB.id == id).first()
        return map_to_utilizacao_entity(utilizacao_db) if utilizacao_db else None
    
    def atualizar(self, utilizacao_entity: utilizacaoConsole.UtilizacaoConsole) -> utilizacaoConsole.UtilizacaoConsole:
        utilizacao_db = self.db.query(UtilizacaoDoConsolePeloClienteDB).filter(
            UtilizacaoDoConsolePeloClienteDB.id == utilizacao_entity.id
        ).first()

        if not utilizacao_db:
            raise Exception("Utilização não encontrada para atualização.")

        utilizacao_db.fim = utilizacao_entity.fim
        self.db.commit()
        self.db.refresh(utilizacao_db)
        return map_to_utilizacao_entity(utilizacao_db)