import requests
import random

SERVIDORES = [
    "http://127.0.0.1:5000",
    "http://127.0.0.1:5001"
]

def fazer_requisicao(metodo, endpoint, dados=None):
    servidores = SERVIDORES.copy()
    random.shuffle(servidores)

    for servidor in servidores:
        try:
            if metodo == "GET":
                resposta = requests.get(f"{servidor}{endpoint}", timeout=2)
            elif metodo == "POST":
                resposta = requests.post(f"{servidor}{endpoint}", json=dados, timeout=2)

            print(f"\n✔ Conectado ao servidor: {servidor}")
            return resposta.json()

        except requests.exceptions.RequestException:
            print(f"\n❌ Falha ao conectar em {servidor}")

    return {"erro": "Todos os servidores estão indisponíveis"}


while True:
    print("\n1 - Cadastrar")
    print("2 - Listar")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Digite o nome: ")
        resultado = fazer_requisicao("POST", "/cadastro", {"nome": nome})
        print(resultado)

    elif opcao == "2":
        resultado = fazer_requisicao("GET", "/listar")
        print(resultado)

    elif opcao == "3":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")