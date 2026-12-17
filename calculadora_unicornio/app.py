import math
import os
from flask import Flask, render_template, request

app = Flask(__name__)

def numero_valido(texto):
    try:
        numero = float(texto)
    except (TypeError, ValueError):
        return None
    return numero if math.isfinite(numero) else None

@app.route('/', methods=['GET', 'POST'])
def calculadora():
    resultado = ""
    if request.method == 'POST':
        numero1 = numero_valido(request.form.get('numero1'))
        numero2 = numero_valido(request.form.get('numero2'))
        operacion = request.form.get('operacion')

        if numero1 is None or numero2 is None:
            resultado = "¡Introduce dos números válidos!"
        elif operacion == 'suma':
            resultado = numero1 + numero2
        elif operacion == 'resta':
            resultado = numero1 - numero2
        elif operacion == 'multiplicacion':
            resultado = numero1 * numero2
        elif operacion == 'division':
            if numero2 != 0:
                resultado = numero1 / numero2
            else:
                resultado = "¡No se puede dividir por cero!"

        if isinstance(resultado, float):
            if not math.isfinite(resultado):
                resultado = "¡El resultado es demasiado grande!"
            elif resultado.is_integer():
                resultado = int(resultado)

    return render_template('calculadora.html', resultado=resultado)

if __name__ == '__main__':
    # Debug mode (Werkzeug debugger) only on request: FLASK_DEBUG=1; binds to localhost only
    app.run(host='127.0.0.1', debug=os.environ.get('FLASK_DEBUG') == '1')
