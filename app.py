from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

# 🔑 Paste your valid Hugging Face token
API_TOKEN = os.getenv("API_KEY")
headers = {"Authorization": f"Bearer {API_TOKEN}"}

MODELS = {
    "en-hi": "Helsinki-NLP/opus-mt-en-hi",
    "hi-en": "Helsinki-NLP/opus-mt-hi-en",
    "en-fr": "Helsinki-NLP/opus-mt-en-fr",
    "fr-en": "Helsinki-NLP/opus-mt-fr-en",
    "en-te": "Helsinki-NLP/opus-mt-en-mul",   # ✅ English → Telugu  works here
    "te-en": "Helsinki-NLP/opus-mt-mul-en"    # ✅ Telugu → English  works here
}

def translate_text(model, text):
    url = f"https://api-inference.huggingface.co/models/{model}"
    payload = {"inputs": text}
    r = requests.post(url, headers=headers, json=payload)

    if r.status_code != 200:
        return f"⚠️ API Error: {r.status_code} – {r.text}"

    result = r.json()
    if isinstance(result, list) and "translation_text" in result[0]:
        return result[0]["translation_text"]
    return f"⚠️ Unexpected response: {result}"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    input_text = ""
    direction = "en-hi"
    if request.method == "POST":
        input_text = request.form["text"]
        direction = request.form["direction"]
        model = MODELS.get(direction, "Helsinki-NLP/opus-mt-en-hi")
        result = translate_text(model, input_text)
    return render_template("index.html",
                           result=result,
                           input_text=input_text,
                           direction=direction)

if __name__ == "__main__":
    app.run(debug=True)
