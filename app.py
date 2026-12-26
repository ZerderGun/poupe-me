from flask import Flask, render_template, request, session, redirect

app = Flask(__name__)
app.secret_key = "chave-de-desenvolvimento"

def calcular_cartela(meta):
    numero = 0
    soma = 0
    while soma < meta:
        numero += 1
        soma += numero
    return numero, soma

@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        valor = int(request.form["meta"])
        session["meta"] = valor
        session["saldo"] = 0
        session["marcados"] = []
        return redirect("/")

    meta = session.get("meta")
    saldo = session.get("saldo", 0)
    marcados = session.get("marcados", [])
    numeros = []
    resultado = None
    guardado = 0
    percentual = 0
    concluido = False
    total = 0
    if meta:
        ultimo, total = calcular_cartela(meta)
        resultado = f"Meta de R$ {meta}: cartela de 1 até {ultimo}, total de R$ {total}."
        numeros = list(range(1, ultimo + 1))
        guardado = sum(marcados)
        percentual = round(guardado / total * 100)
        concluido = len(marcados) == ultimo
    return render_template("index.html", resultado=resultado, numeros=numeros,
                           meta=meta, saldo=saldo, marcados=marcados,
                           guardado=guardado, percentual=percentual,
                           concluido=concluido, total=total)

@app.route("/depositar", methods=["POST"])
def depositar():
    valor = int(request.form["deposito"])
    session["saldo"] = session.get("saldo", 0) + valor
    return redirect("/")

@app.route("/reiniciar", methods=["POST"])
def reiniciar():
    session.clear()
    return redirect("/")

@app.route("/marcar/<int:numero>", methods=["POST"])
def marcar(numero):
    marcados = session.get("marcados", [])
    saldo = session.get("saldo", 0)
    if numero not in marcados and saldo >= numero:
        marcados.append(numero)
        session["marcados"] = marcados
        session["saldo"] = saldo - numero
    return redirect("/")

@app.route("/desmarcar/<int:numero>", methods=["POST"])
def desmarcar(numero):
    marcados = session.get("marcados", [])
    if numero in marcados:
        marcados.remove(numero)
        session["marcados"] = marcados
        session["saldo"] = session.get("saldo", 0) + numero
    return redirect("/")

@app.route("/refazer", methods=["POST"])
def refazer():
    session["saldo"] = 0
    session["marcados"] = []
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)