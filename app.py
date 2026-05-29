from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", resultado=None, erro=None)

@app.route("/calcular", methods=["POST"])
def calcular():
    erro = None
    resultado = None

    try:
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operacao = request.form["operacao"]

        if operacao == "soma":
            resultado = num1 + num2
        elif operacao == "subtracao":
            resultado = num1 - num2
        elif operacao == "multiplicacao":
            resultado = num1 * num2
        elif operacao == "divisao":
            if num2 == 0:
                erro = "Erro: divisão por zero não é permitida."
            else:
                resultado = num1 / num2

        if resultado is not None:
            resultado = round(resultado, 10)
            if resultado == int(resultado):
                resultado = int(resultado)

    except ValueError:
        erro = "Erro: insira apenas números válidos."

    return render_template("index.html", resultado=resultado, erro=erro,
                           num1=request.form.get("num1", ""),
                           num2=request.form.get("num2", ""),
                           operacao=request.form.get("operacao", "soma"))

if __name__ == "__main__":
    app.run(debug=True)
