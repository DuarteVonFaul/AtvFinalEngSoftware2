from . import * 


class SQLitePlataformaRepository(IPlataformaRepository):
    def __init__(self, db_session: Session):
        self.db = db_session

    def salvar(self, plataforma_entity: plataforma.Plataforma) -> plataforma.Plataforma:
        plataforma_db = PlataformaDB(nome=plataforma_entity.nome)
        self.db.add(plataforma_db)
        self.db.commit()
        self.db.refresh(plataforma_db)
        return map_to_plataforma_entity(plataforma_db)

    def buscar_por_id(self, id: int) -> Optional[plataforma.Plataforma]:
        plataforma_db = self.db.query(PlataformaDB).filter(PlataformaDB.id == id).first()
        return map_to_plataforma_entity(plataforma_db) if plataforma_db else None