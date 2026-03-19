from flask import Flask, request, jsonify
from flask_migrate import Migrate
from db import db

from models.tarefas import Tarefas

app = Flask(__name__)

app.config["SQLALCHEMY_TRACK_NOTIFICATIONS"] = False
app.config["SQLALCHEMY_DATABASE_URI"] = 'mysql://root:root@localhost/flask'

db.init_app(app)
migrate = Migrate(app,db)

@app.route('/')
def Ola():
    return "<h1>Ola mundo</h1>"

# tarefas = []

# tarefas_id_controle = 1

@app.route('/tarefas', methods=['POST'])
def criar_tarefa():
    # global tarefas_id_controle
    data = request.get_json()
    # tarefas.append({
    #     "id": tarefas_id_controle,
    #     "titulo": data.get("titulo"),
    #     "descricao": data.get("descricao"),
    #     "completa": data.get("completa")
    # })
    nova_tarefa = Tarefas(
         titulo=data.get("titulo"),
         descricao=data.get("descricao", ""),
         completa=data.get("completa")
     )

    db.session.add(nova_tarefa)
    db.session.commit()
    # tarefas_id_controle += 1
    return jsonify({
        'message': "Tarefa criada com sucesso",
        'tarefa': nova_tarefa.as_dict()
    }),201

@app.route('/tarefas', methods=['GET'])
def get_tarefas():
    return jsonify(
        {
        "tarefas": tarefas,
        "total": len(tarefas)
        }
    )

@app.route("/tarefas/<int:tarefa_id>", methods=['GET'])
def get_tarefa(tarefa_id):
    tarefa = next((t for t in tarefas if t['id'] == tarefa_id), None)

    if not tarefa:
        return jsonify({'message': "Tarefa não encontrada!"}), 404

    return jsonify(tarefa)

@app.route("/tarefas/<int:tarefa_id>", methods=['PUT'])
def update_tarefa(tarefa_id):
    tarefa = next((t for t in tarefas if t['id'] == tarefa_id), None)

    if not tarefa:
        return jsonify({'message': "Tarefa não encontrada!"}), 404

    data = request.get_json()

    tarefa['titulo'] = data.get('titulo', tarefa['titulo'])
    tarefa['descricao'] = data.get('descricao', tarefa['descricao'])
    tarefa['completa'] = data.get('completa', tarefa['completa'])

    return jsonify({
        "message": "Tarefa atualizada com sucesso!",
        "tarefa": tarefa
    })

@app.route("/tarefas/<int:tarefa_id>", methods=['DELETE'])
def delete_tarefa(tarefa_id):
    global tarefas
    tarefa = next((t for t in tarefas if t['id'] == tarefa_id), None)

    if not tarefa:
        return jsonify({'message': "Tarefa não encontrada!"}), 404

    tarefas = [t for t in tarefas if t['id'] != tarefa_id]

    return jsonify({"message": "Tarefa excluida com sucesso!"})

if __name__ == '__main__':
    app.run(debug = True)
