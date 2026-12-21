from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tarefas = {}


class NovaTarefa(BaseModel):
    titulo: str


class AtualizarTarefa(BaseModel):
    titulo: str
    concluida: bool


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tarefas")
def listar_tarefas():
    return list(tarefas.values())
    
@app.post("/tarefas", status_code=201)
def criar_tarefa(dados: NovaTarefa):
    id_tarefa = len(tarefas) + 1

    tarefa = {
        "id": id_tarefa,
        "titulo": dados.titulo,
        "concluida": False
    }

    tarefas[id_tarefa] = tarefa
    return tarefa


@app.get("/tarefas/{id_tarefa}")
def consultar_tarefa(id_tarefa: int):
    if id_tarefa not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    return tarefas[id_tarefa]


@app.put("/tarefas/{id_tarefa}")
def atualizar_tarefa(id_tarefa: int, dados: AtualizarTarefa):
    if id_tarefa not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    tarefas[id_tarefa]["titulo"] = dados.titulo
    tarefas[id_tarefa]["concluida"] = dados.concluida

    return tarefas[id_tarefa]