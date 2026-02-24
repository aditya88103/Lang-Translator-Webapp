from pathlib import Path
from flask import Flask, jsonify, request, render_template
from transformers import MarianMTModel, MarianTokenizer

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, 
            template_folder=str(BASE_DIR / "templates"),
            static_folder=str(BASE_DIR / "static"),
            static_url_path="/static")

model_name = "Helsinki-NLP/opus-mt-en-hi"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)



@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/translate")
def translate():
    try:
        data = request.json
        text = data.get("text", "").strip()
        
        if not text:
            return jsonify({"error": "text required"}), 400
        
        inputs = tokenizer(text, return_tensors="pt", max_length=512, truncation=True)
        outputs = model.generate(**inputs, max_length=256)
        translated = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        return jsonify({
            "translation": translated,
            "translated_text": translated,
            "target_lang": "hi"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
