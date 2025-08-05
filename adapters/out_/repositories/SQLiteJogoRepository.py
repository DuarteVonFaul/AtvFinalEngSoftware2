from . import *

class SQLiteJogoRepository(IJogoRepository):
    def __init__(self, db_session: Session):
        self.db = db_session

    def salvar(self, jogo_entity: jogo.Jogo) -> jogo.Jogo:
        jogo_db = JogoDB(titulo=jogo_entity.titulo)
        self.db.add(jogo_db)
        self.db.commit()
        self.db.refresh(jogo_db)
        return map_to_jogo_entity(jogo_db)

    def buscar_por_id(self, id: int) -> Optional[jogo.Jogo]:
        jogo_db = self.db.query(JogoDB).filter(JogoDB.id == id).first()
        return map_to_jogo_entity(jogo_db) if jogo_db else None