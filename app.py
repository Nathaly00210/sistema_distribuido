from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

ARQUIVO = "dados.json"

if os.path.exists(ARQUIVO):
    with open(ARQUIVO, "r") as f:
        cadastros = json.load(f)
else:
    cadastros = []

@app.route("/cadastro", methods=["POST"])
def cadastrar():
    dados = request.get_json()
    print(dados)

    if not dados or "nome" not in dados or not dados["nome"].strip():
        return jsonify({"erro": "Nome é obrigatório"}), 400

    nome = dados["nome"]
    cadastros.append(nome)
    with open(ARQUIVO, "w") as f:
        json.dump(cadastros, f)

    return jsonify({
        "mensagem": f"Cadastro de {nome} realizado com sucesso!",
        "usuario": nome
    }), 201


@app.route("/listar", methods=["GET"])
def listar():
    return jsonify({
        "status": "sucesso",
        "total": len(cadastros),
        "dados": cadastros
    }), 200

if __name__ == "__main__":
    import sys

    porta = 5000
    if len(sys.argv) > 1:
        porta = int(sys.argv[1])

    app.run(debug=True, port=porta)

@app.route("/")
def home():
    return "Sistema distribuído está online!"