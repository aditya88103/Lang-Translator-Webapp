# Indian Language Translator Web App

Multi-language translation web app built with Flask. Translates between 10 Indian languages and English using the free MyMemory API.

## Features

- Supports 10 Indian languages: Hindi, Tamil, Telugu, Kannada, Malayalam, Marathi, Gujarati, Bengali, Punjabi, and English
- Simple, responsive web UI with language selectors
- REST API endpoint for programmatic translation
- Free, no API key required
- Clean and minimal codebase (64 lines of Python)

## Supported Languages

- English (en)
- Hindi (hi)
- Tamil (ta)
- Telugu (te)
- Kannada (kn)
- Malayalam (ml)
- Marathi (mr)
- Gujarati (gu)
- Bengali (bn)
- Punjabi (pa)

## Project Structure

```
aitranslator-webapp/
├── app.py                 # Flask backend (64 lines)
├── requirements.txt       # Minimal dependencies
├── templates/
│   └── index.html        # Complete UI (HTML + CSS + JS)
├── static/
│   └── favicon.ico
└── README.md
```

## Local Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the app:

```bash
python app.py
```

3. Open in browser:

```
http://127.0.0.1:5001
```

## API Reference

### `GET /`

Returns the main translation UI page.

### `POST /api/translate`

Translates text from source language to target language.

**Request:**

```json
{
  "text": "Hello world",
  "source_lang": "en",
  "target_lang": "hi"
}
```

**Response:**

```json
{
  "translation": "नमस्ते दुनिया",
  "translated_text": "नमस्ते दुनिया",
  "source_lang": "en",
  "target_lang": "hi"
}
```

## Translation Engine

Uses the free **MyMemory API** (`https://api.mymemory.translated.net/`) which:
- Supports 100+ language pairs
- No authentication required
- No rate limiting for reasonable usage
- Community-contributed translations

## Example Usage

```bash
curl -X POST http://127.0.0.1:5001/api/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello","source_lang":"en","target_lang":"hi"}'
```

## Dependencies

- Flask 3.1.3 - Web framework
- requests 2.32.5 - HTTP client for MyMemory API
- `MAX_INPUT_CHARS` default: `2000`
- `MAX_OUTPUT_TOKENS` default: `256`
- `PORT` default: `5000`

## Troubleshooting

- CSS/JS not loading: ensure you are running `python app.py` from `aitranslator.setup/`
- Translation errors: install `deep-translator` or check internet access
- Port in use: run with `PORT=5001` and open `http://127.0.0.1:5001`
