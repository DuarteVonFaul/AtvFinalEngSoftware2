from . import * 

class SQLiteConsoleRepository(IConsoleRepository):
    def __init__(self, db_session: Session):
        self.db = db_session

    def salvar(self, console_entity: console.Console, acessorios_entities: List[acessorio.Acessorio]) -> console.Console:
        ids_acessorios = [ac.id for ac in acessorios_entities]
        acessorios_db = self.db.query(AcessorioDB).filter(AcessorioDB.id.in_(ids_acessorios)).all()

        console_db = ConsoleDB(
            nome=console_entity.nome,
            preco_por_hora=console_entity.preco_por_hora,
            consoles_compativeis=acessorios_db
        )
        self.db.add(console_db)
        self.db.commit()
        self.db.refresh(console_db)
        return map_to_console_entity(console_db)
    
    def buscar_por_id(self, id: int) -> Optional[console.Console]:
        console_db = self.db.query(ConsoleDB).filter(ConsoleDB.id == id).first()
        return map_to_console_entity(console_db) if console_db else None