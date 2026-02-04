from flask import Flask, render_template, request, jsonify
from transformers import pipeline
import base64
from PIL import Image
import io

app = Flask(__name__)

# Modelo de emociones faciales
emotion_classifier = pipeline(
    "image-classification",
    model="dima806/facial_emotions_image_detection"
)

@app.route("/")
def index():
    return render_template("camara.html")

@app.route("/analizar", methods=["POST"])
def analizar():
    data = request.json["image"]
    image_data = base64.b64decode(data.split(",")[1])
    image = Image.open(io.BytesIO(image_data)).convert("RGB")

    resultados = emotion_classifier(image)
    mejor = resultados[0]

    return jsonify({
        "emocion": mejor["label"],
        "confianza": round(mejor["score"] * 100, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
