from . import * 


class SQLiteAcessorioRepository(IAcessorioRepository):
    def __init__(self, db_session: Session):
        self.db = db_session
    
    def salvar(self, acessorio_entity: acessorio.Acessorio) -> acessorio.Acessorio:
        acessorio_db = AcessorioDB(nome=acessorio_entity.nome, preco_diario=acessorio_entity.preco_diario)
        self.db.add(acessorio_db)
        self.db.commit()
        self.db.refresh(acessorio_db)
        return map_to_acessorio_entity(acessorio_db)

    def buscar_por_id(self, id: int) -> Optional[acessorio.Acessorio]:
        acessorio_db = self.db.query(AcessorioDB).filter(AcessorioDB.id == id).first()
        return map_to_acessorio_entity(acessorio_db) if acessorio_db else None

    def buscar_por_ids(self, ids: List[int], console_id:int) -> List[acessorio.Acessorio]:
        acessorios_db = self.db.query(AcessorioDB).filter(AcessorioDB.id.in_(ids), 
                                                          AcessorioDB.consoles_compativeis.any(ConsoleDB.id == console_id)).all()
        return [map_to_acessorio_entity(db_obj) for db_obj in acessorios_db]
