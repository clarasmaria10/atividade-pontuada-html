from datetime import datetime
from flask import Flask, render_template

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
    return render_template("servicos.html")

if __name__ == "__main__":
    app.run(debug=True)