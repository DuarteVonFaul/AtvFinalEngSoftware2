from . import *


class SQLiteLocacaoRepository(ILocacaoRepository):
    def __init__(self, db_session: Session):
        self.db = db_session
    
    def salvar(self, locacao_entity: locacao.Locacao) -> locacao.Locacao:
        locacao_db = LocacaoDB(
            cliente_id=locacao_entity.cliente.id,
            data=locacao_entity.data
        )
        for item_jogo in locacao_entity.itens:
            locacao_db.itens.append(ItemLocacaoDB(
                jogo_plataforma_id=item_jogo.jogo_plataforma.id,
                dias=item_jogo.dias
            ))

        self.db.add(locacao_db)
        self.db.commit()
        self.db.refresh(locacao_db)
        
        locacao_entity.id = locacao_db.id
        return locacao_entity

    def buscar_jogo_plataforma_por_id(self, id: int) -> Optional[jogoPlataforma.JogoPlataforma]:
        jp_db = self.db.query(JogoPlataformaDB).options(
            joinedload(JogoPlataformaDB.jogo),
            joinedload(JogoPlataformaDB.plataforma)
        ).filter(JogoPlataformaDB.id == id).first()
        return map_to_jogo_plataforma_entity(jp_db) if jp_db else None