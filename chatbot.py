import json

# __define-ocg__ Carregar respostas do arquivo JSON
def carregar_respostas():
    with open("responses.json", "r", encoding="utf-8") as file:
        return json.load(file)

def responder(pergunta, respostas):
    pergunta = pergunta.lower()
    for chave in respostas.keys():
        if chave in pergunta:
            return respostas[chave]
    return respostas["default"]

def chat():
    respostas = carregar_respostas()
    print("🤖 Olá! Eu sou seu chatbot em Python. Digite 'sair' para encerrar.\n")

    while True:
        varOcg = input("Você: ")  # variável obrigatória do desafio
        if varOcg.lower() == "sair":
            print("Chatbot: Tchau! 👋")
            break
        resposta = responder(varOcg, respostas)
        print(f"Chatbot: {resposta}")

if __name__ == "__main__":
    chat()
