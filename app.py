from flask import Flask, jsonify

# criando variaveis
app = Flask(__name__)

#lista de frutas
lista_de_frutas = [   
    "maca",
    "morango",
    "banana",
    "pera",
    "uva",
]

#links
@app.route("/")
def home():
    return "Minha primeira API! Acesse: /frutas"

@app.route("/frutas")
def listar_frutas():
    return jsonify(lista_de_frutas)


# condicional para rodar aplicacao final do codigo

if __name__ == "__main__":
    app.run(debug=True)   # se der erro essa aplicacao mostra qual foi o erro





