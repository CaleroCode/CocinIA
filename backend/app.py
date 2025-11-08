from flask import Flask, request, jsonify, render_template
from model.gpt2_model import generar_receta
from model.prompt_engineering import generar_prompt


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generar", methods=["POST"])
def generar():
    data = request.get_json()
    ingredientes = data.get("ingredientes", [])
    preferencias = data.get("preferencias", "")

    prompt = generar_prompt(ingredientes, preferencias)
    receta = generar_receta(prompt)

    return jsonify({"receta": receta})

if __name__ == "__main__":
    app.run(debug=True)