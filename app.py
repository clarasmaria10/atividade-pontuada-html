from datetime import datetime
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.context_processor
def ano_atual():
    return {"anoAtual": datetime.now().year}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contato")
def contato():
    return render_template("contato.html")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

@app.route("/portifolio")
def portifolio():
    return render_template("portifolio.html")

@app.route("/equipe")
def equipe():
    return render_template("equipe.html")

@app.route("/servicos")
def servicos():
    lista_servicos = [
        {
            "nome": "Banho e Tosa",
            "descricao": "Banho quentinho, secagem cuidadosa e tosa higiênica ou na tesoura.",
            "imagem": "img/banhoetosa.jpg",
        },
        {
            "nome": "Consulta Veterinária",
            "descricao": "Acompanhamento de rotina, check-up e orientações de saúde.",
            "imagem": "img/consulta-veterinaria.jpg",
        },
        {
            "nome": "Creche e Hospedagem",
            "descricao": "Espaço seguro e supervisionado para o seu pet brincar e descansar.",
            "imagem": "img/creche.jpg",
        },
    ]
    return render_template("servicos.html", servicos=lista_servicos)

@app.route('/img/<path:filename>')
def imagens(filename):
    return send_from_directory('img', filename)

if __name__ == "__main__":
    app.run(debug=True)