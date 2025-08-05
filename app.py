from fastapi import FastAPI
from adapters.in_.controllers import clienteController, utilizacaoController
from adapters.db.database import database
from adapters import *

app = FastAPI(
    title="API de Locadora",
    description="Sistema para gerenciamento de locações e utilização de consoles."
)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Bem-vindo à API da Locadora!"}

app.include_router(clienteController.resoucer(database.mySession()))
app.include_router(utilizacaoController.resoucer(database.mySession()))



