from pathlib import Path
from flask import Flask, jsonify, request, render_template
import requests

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, 
            template_folder=str(BASE_DIR / "templates"),
            static_folder=str(BASE_DIR / "static"),
            static_url_path="/static")

def translate_google(text, source_lang, target_lang):
    """Translate using Google Translate API (free version)"""
    try:
        # Using Google Translate's public API endpoint
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        translate_url = "https://translate.googleapis.com/translate_a/single"
        params = {
            'client': 'gtx',
            'sl': source_lang,
            'tl': target_lang,
            'dt': 't',
            'q': text
        }
        
        response = requests.get(translate_url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse the response - it returns nested arrays
        result = response.json()
        translated = result[0][0][0] if result and result[0] else text
        
        return translated
    except Exception as e:
        return None

@app.get("/")
def index():
    return render_template("index.html")

def split_text_by_sentences(text, max_length=450):
    """Split text into chunks by sentences to avoid breaking mid-word"""
    sentences = text.replace('।', '.').split('.')
    chunks = []
    current_chunk = ""
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        
        if len(current_chunk) + len(sentence) + 1 <= max_length:
            if current_chunk:
                current_chunk += ". " + sentence
            else:
                current_chunk = sentence
        else:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = sentence
    
    if current_chunk:
        chunks.append(current_chunk)
    
    return chunks if chunks else [text[:max_length]]

@app.post("/api/translate")
def translate():
    try:
        data = request.json
        text = data.get("text", "").strip()
        source_lang = data.get("source_lang", "en")
        target_lang = data.get("target_lang", "hi")
        
        if not text:
            return jsonify({"error": "text required"}), 400
        
        # Split long text into chunks
        chunks = split_text_by_sentences(text, max_length=450)
        translated_parts = []
        
        # Translate each chunk using Google Translate
        for chunk in chunks:
            translated_chunk = translate_google(chunk, source_lang, target_lang)
            if translated_chunk:
                translated_parts.append(translated_chunk)
            else:
                translated_parts.append(chunk)
        
        # Combine translated chunks
        translated = " ".join(translated_parts)
        
        return jsonify({
            "translation": translated,
            "translated_text": translated,
            "source_lang": source_lang,
            "target_lang": target_lang
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
