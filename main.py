from fastapi import FastAPI
app = FastAPI()

class Tarefa:
    def __init__(self, id: int , descricao: str) :
        self.id = id
        self.descricao = descricao
        self.status = "em progresso"

tarefas: list[Tarefa] = []


@app.post("/tarefas/")
def retorna_lista():
    return tarefas

@app.get("/descricao")
def criar_tarefa(descricao: str):
    id = len(tarefas) + 1
    if id not in tarefas:
        tarefa = Tarefa(id, descricao)
        tarefas.append(tarefa)
    else:
        return "Ja existe uma tarefa"


@app.delete("/excluir/{id}")
def excluir_tarefas(id: int):
    for tarefa in tarefas:
        if tarefa.id == id:
            tarefas.remove(tarefa)
            return
    return "Nao foi encontrada sua tarefa"

@app.post("/status/")
def status_tarefa(status: str):
    resultado = []
    for pogre in tarefas:
        if pogre.status == status:
            resultado.append(pogre)
    return resultado

@app.post("/concluir/{id}")
def concluir_tarefa(id: int):
    for tarefa in tarefas:
        if tarefa.id == id:
            tarefa.status = "concluido"
            return tarefa
    return "nao foi possivel achar a tarefa"

@app.put("/tarefa/{id}")
def atualizar_tarefa(id: int , descricao: str):
    for tarefa in tarefas:
        if tarefa.id == id:
            tarefa.descricao = descricao
            return tarefa
    return "Nao foi possivel retornar"
