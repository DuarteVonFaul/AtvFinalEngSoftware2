from . import *


class SQLiteClienteRepository(IClienteRepository):
    def __init__(self, db_session: Session):
        self.db = db_session

    def salvar(self, cliente_entity: cliente.Cliente, password:str) -> cliente.Cliente:
        cliente_db = ClienteDB(
            nome=cliente_entity.nome,
            email=cliente_entity.email,
            telefone=cliente_entity.telefone,
            senha=password
        )
        self.db.add(cliente_db)
        self.db.commit()
        self.db.refresh(cliente_db)
        return map_to_cliente_entity(cliente_db)

    def buscar_por_id(self, id: int) -> Optional[cliente.Cliente]:
        cliente_db = self.db.query(ClienteDB).filter(ClienteDB.id == id).first()
        return map_to_cliente_entity(cliente_db) if cliente_db else None