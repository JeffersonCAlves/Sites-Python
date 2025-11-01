# Atividade

from flask import Flask, jsonify

# criando variaveis
app = Flask(__name__)

#lista de filmes
lista_de_filmes = [   
    "Troia",
    "Gladiador",
    "10 coisas que eu odeio em voce",
    "Ratatue",
    "Homem aranha sem volta para casa",
]

#links
@app.route("/")
def home():
    return "API de filmes no ar! Acesse: /filmes"

@app.route("/filmes")
def listar_filmes():
    return jsonify(lista_de_filmes)


# condicional para rodar aplicacao final do codigo

if __name__ == "__main__":
    app.run(debug=True)  

    