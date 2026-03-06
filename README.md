# Joke Bot 🤖

A Flask-based chatbot that tells jokes from a curated database, powered by OpenRouter AI.

## Features

- Interactive chat interface
- Curated joke database
- AI-powered responses using OpenRouter
- Docker support for easy deployment
- Conversation history tracking

## Prerequisites

- Python 3.8+
- Docker and Docker Compose (optional)
- OpenRouter API key ([Get one here](https://openrouter.ai/))

## Quick Start

### With Docker (Recommended)

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <repo-name>
```

2. Create your environment file:
```bash
cd app
cp .env.example .env
```

3. Add your OpenRouter API key to `app/.env`:
```
OPENROUTER_API_KEY=your_api_key_here
```

4. Run with Docker:
```bash
docker-compose up --build
```

5. Visit `http://localhost:5000` in your browser

### Without Docker

1. Clone and navigate to the app directory:
```bash
git clone <your-repo-url>
cd <repo-name>/app
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OpenRouter API key
```

5. Fetch jokes (first time only):
```bash
python src/joke_api.py
```

6. Run the app:
```bash
python app.py
```

7. Visit `http://localhost:5000` in your browser

## Project Structure

```
.
├── app/
│   ├── src/
│   │   ├── joke_api.py          # Joke fetching logic
│   │   └── openrouter_chat.py   # OpenRouter integration
│   ├── templates/
│   │   └── index.html           # Chat interface
│   ├── data/
│   │   └── jokes_dataset.json   # Cached jokes
│   ├── app.py                   # Main Flask application
│   ├── requirements.txt         # Python dependencies
│   ├── Dockerfile              # Docker configuration
│   └── docker-compose.yml      # Docker Compose setup
├── .gitignore
├── LICENSE
└── README.md
```

## Configuration

The application uses environment variables for configuration. Copy `.env.example` to `.env` and update:

- `OPENROUTER_API_KEY`: Your OpenRouter API key (required)
- `docker_user`: Your Docker username (optional, for Docker deployments)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Powered by [OpenRouter](https://openrouter.ai/)
- Built with Flask
