from app import criar_app


def cliente():
    return criar_app().test_client()


def test_health():
    resposta = cliente().get("/health")
    assert resposta.status_code == 200
    assert resposta.get_json() == {"status": "ok"}


def test_criar_e_listar_tarefa():
    c = cliente()
    resposta = c.post("/tarefas", json={"titulo": "Estudar Docker"})
    assert resposta.status_code == 201
    assert resposta.get_json()["titulo"] == "Estudar Docker"
    assert len(c.get("/tarefas").get_json()) == 1


def test_titulo_vazio_retorna_400():
    resposta = cliente().post("/tarefas", json={"titulo": "   "})
    assert resposta.status_code == 400


def test_concluir_tarefa():
    c = cliente()
    tarefa = c.post("/tarefas", json={"titulo": "Fazer o deploy"}).get_json()
    resposta = c.post(f"/tarefas/{tarefa['id']}/concluir")
    assert resposta.status_code == 200
    assert resposta.get_json()["concluida"] is True


def test_concluir_inexistente_retorna_404():
    resposta = cliente().post("/tarefas/99/concluir")
    assert resposta.status_code == 404