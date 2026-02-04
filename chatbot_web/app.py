from flask import Flask, render_template, request
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

app = Flask(__name__)

modelo = "google/flan-t5-small"
tokenizer = AutoTokenizer.from_pretrained(modelo)
model = AutoModelForSeq2SeqLM.from_pretrained(modelo)

@app.route("/", methods=["GET", "POST"])
def index():
    respuesta = ""
    pregunta = ""

    if request.method == "POST":
        pregunta = request.form["pregunta"]
        prompt = f"Answer clearly and briefly: {pregunta}"
        inputs = tokenizer(prompt, return_tensors="pt")
        outputs = model.generate(**inputs, max_length=100)
        respuesta = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return render_template("index.html", respuesta=respuesta, pregunta=pregunta)

if __name__ == "__main__":
    app.run(debug=True)
