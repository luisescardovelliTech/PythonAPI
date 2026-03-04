from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def Ola():
    return "<h1>Ola mundo</h1>"

tarefas = []

tarefas_id_controle = 1

@app.route('/tarefas', methods=["POST"])
def criar_tarefa():
    global tarefas_id_controle
    data = request.get_json()
    tarefas.append({
        "id": tarefas_id_controle,
        "titulo": data.get("titulo"),
        "descricao": data.get("descricao"),
        "completa": data.get("completa")
    })

    tarefas_id_controle += 1
    return jsonify({
        'message': "Tarefa criada com sucesso",
        'tarefa': tarefas
    }),201

if __name__ == '__main__':
    app.run(debug = True)
