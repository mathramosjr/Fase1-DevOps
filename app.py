import logging

from flask import Flask, jsonify, request

from tarefas import ListaDeTarefas

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def criar_app():
    app = Flask(__name__)
    lista = ListaDeTarefas()

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/tarefas")
    def listar():
        return jsonify(lista.listar())

    @app.post("/tarefas")
    def adicionar():
        dados = request.get_json(silent=True) or {}
        titulo = dados.get("titulo")
        if not isinstance(titulo, str):
            titulo = ""
        try:
            tarefa = lista.adicionar(titulo)
        except ValueError as erro:
            return jsonify(erro=str(erro)), 400
        app.logger.info("Tarefa criada: %s", tarefa["id"])
        return jsonify(tarefa), 201

    @app.post("/tarefas/<int:id_tarefa>/concluir")
    def concluir(id_tarefa):
        try:
            tarefa = lista.concluir(id_tarefa)
        except KeyError:
            return jsonify(erro="Tarefa não encontrada"), 404
        return jsonify(tarefa)

    return app


app = criar_app()