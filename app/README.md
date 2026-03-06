# Joke Bot

A Flask-based chatbot that tells jokes from a curated database, powered by OpenRouter AI.

## Setup

1. Add your OpenRouter API key to `.env`:
```
OPENROUTER_API_KEY=your_api_key_here
```

2. Run with Docker:
```bash
docker-compose up --build
```

3. Visit `http://localhost:5000` in your browser

## Without Docker

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Fetch jokes (first time only):
```bash
python src/joke_api.py
```

3. Run the app:
```bash
python app.py
```
