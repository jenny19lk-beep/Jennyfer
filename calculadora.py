from flask import Flask, render_template_string

app = Flask(__name__)

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b

HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Calculadora</title>
    <style>
        :root {
            color-scheme: dark;
            font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #111827 45%, #0b1120 100%);
            color: #e2e8f0;
        }
        * { box-sizing: border-box; }
        body {
            margin: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }
        .wrapper {
            width: min(440px, 100%);
            border-radius: 32px;
            padding: 32px;
            background: rgba(15, 23, 42, 0.88);
            backdrop-filter: blur(20px);
            box-shadow: 0 30px 70px rgba(15, 23, 42, 0.45);
            border: 1px solid rgba(148, 163, 184, 0.16);
        }
        .title {
            margin: 0 0 20px;
            font-size: 28px;
            letter-spacing: -0.03em;
            text-align: center;
        }
        .inputs {
            display: grid;
            gap: 16px;
        }
        input {
            width: 100%;
            padding: 16px 18px;
            border-radius: 18px;
            border: 1px solid rgba(148, 163, 184, 0.18);
            background: rgba(15, 23, 42, 0.7);
            color: #e2e8f0;
            font-size: 16px;
            outline: none;
            transition: border-color 0.2s ease, transform 0.2s ease;
        }
        input:focus {
            border-color: #60a5fa;
            transform: translateY(-1px);
        }
        .buttons {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 14px;
            margin-top: 24px;
        }
        button {
            border: none;
            border-radius: 16px;
            padding: 16px 0;
            font-size: 22px;
            cursor: pointer;
            color: white;
            background: linear-gradient(135deg, #3b82f6, #2563eb);
            box-shadow: 0 12px 25px rgba(59, 130, 246, 0.25);
            transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease;
        }
        button:hover {
            transform: translateY(-2px);
            filter: brightness(1.05);
        }
        button.operation {
            background: linear-gradient(135deg, #fbbf24, #f97316);
        }
        #resultado {
            margin-top: 28px;
            padding: 20px;
            border-radius: 22px;
            background: rgba(30, 41, 59, 0.9);
            border: 1px solid rgba(148, 163, 184, 0.12);
            text-align: center;
            font-size: 20px;
            min-height: 64px;
            display: grid;
            place-content: center;
            color: #cbd5e1;
        }
        .hint {
            margin-top: 18px;
            text-align: center;
            color: #94a3b8;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="wrapper">
        <h1 class="title">Calculadora moderna</h1>
        <div class="inputs">
            <input type="number" id="a" placeholder="Primer número" step="any">
            <input type="number" id="b" placeholder="Segundo número" step="any">
        </div>
        <div class="buttons">
            <button onclick="calcular('+')">+</button>
            <button onclick="calcular('-')">-</button>
            <button class="operation" onclick="calcular('*')">×</button>
            <button class="operation" onclick="calcular('/')">/</button>
        </div>
        <div id="resultado">Introduce valores y elige una operación</div>
        <p class="hint">Usa los botones para realizar la operación. El resultado aparece aquí.</p>
    </div>
    <script>
        async function calcular(op) {
            const a = parseFloat(document.getElementById('a').value);
            const b = parseFloat(document.getElementById('b').value);
            const resultado = document.getElementById('resultado');
            if (isNaN(a) || isNaN(b)) {
                resultado.textContent = 'Error: número inválido';
                return;
            }
            resultado.textContent = 'Calculando...';
            const response = await fetch('/calc', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({a, b, op})
            });
            const data = await response.json();
            resultado.textContent = data.resultado;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/calc', methods=['POST'])
def calc():
    from flask import request
    data = request.json
    try:
        a, b = float(data['a']), float(data['b'])
        op = data['op']
        resultado = (sumar(a, b) if op == '+' else
                     restar(a, b) if op == '-' else
                     multiplicar(a, b) if op == '*' else
                     dividir(a, b))
        return {'resultado': f'{a} {op} {b} = {resultado}'}
    except ZeroDivisionError:
        return {'resultado': 'Error: división por cero'}
    except Exception as e:
        return {'resultado': f'Error: {str(e)}'}

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
