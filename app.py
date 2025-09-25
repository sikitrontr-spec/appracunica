from flask import Flask, render_template_string, request

app = Flask(__name__)

# Cene po ml
prices = {
    "resin": 1900 / 1000,   # 1.9 rsd/ml
    "color": 250 / 18,      # ~13.89 rsd/ml
    "thinner": 690 / 60,    # 11.5 rsd/ml
    "varnish": 350 / 18     # ~19.44 rsd/ml
}

# HTML template sa dodatim poljima za alkohol i kutiju
template = """
<!DOCTYPE html>
<html lang="sr">
<head>
    <meta charset="UTF-8">
    <title>Kalkulator troškova</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f5f7fa;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }
        .container {
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            max-width: 400px;
            width: 100%;
        }
        h2 {
            text-align: center;
            margin-bottom: 20px;
            color: #333;
        }
        label {
            font-weight: bold;
            display: block;
            margin: 10px 0 5px;
        }
        input {
            width: 100%;
            padding: 8px;
            border: 1px solid #ccc;
            border-radius: 6px;
        }
        button {
            margin-top: 20px;
            width: 100%;
            padding: 10px;
            border: none;
            border-radius: 6px;
            background: #007BFF;
            color: white;
            font-size: 16px;
            cursor: pointer;
        }
        button:hover {
            background: #0056b3;
        }
        .result {
            margin-top: 20px;
            padding: 12px;
            background: #e9f7ef;
            border: 1px solid #d4edda;
            border-radius: 6px;
            color: #155724;
            font-weight: bold;
            text-align: center;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Kalkulator troškova</h2>
        <form method="post">
            <label for="resin">Resin (ml):</label>
            <input type="number" name="resin" step="0.01">

            <label for="color">Boja (ml):</label>
            <input type="number" name="color" step="0.01">

            <label for="thinner">Thinner (ml):</label>
            <input type="number" name="thinner" step="0.01">

            <label for="varnish">Varnish (ml):</label>
            <input type="number" name="varnish" step="0.01">

            <label for="alcohol">Alkohol (RSD):</label>
            <input type="number" name="alcohol" value="94" step="0.01">

            <label for="box">Kutija (RSD):</label>
            <input type="number" name="box" value="32" step="0.01">

            <button type="submit">Izračunaj cenu</button>
        </form>

        {% if total is not none %}
        <div class="result">
            Ukupna cena: {{ "%.2f" | format(total) }} RSD
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    total = None
    if request.method == "POST":
        resin_ml = float(request.form.get("resin", 0))
        color_ml = float(request.form.get("color", 0))
        thinner_ml = float(request.form.get("thinner", 0))
        varnish_ml = float(request.form.get("varnish", 0))
        alcohol = float(request.form.get("alcohol", 94))
        box = float(request.form.get("box", 32))

        total = (
            resin_ml * prices["resin"] +
            color_ml * prices["color"] +
            thinner_ml * prices["thinner"] +
            varnish_ml * prices["varnish"] +
            alcohol +
            box
        )
    return render_template_string(template, total=total)

if __name__ == "__main__":
    app.run(debug=True)
