# Upwork API Technical Support Bot

A Streamlit-based RAG assistant for Upwork API documentation.

streamlit link: https://upwork-api-technical-support-bot-kd6gef6brmextm2v5b7tiy.streamlit.app/

## Run locally

1. Activate the virtual environment:

```powershell
& .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Set your DeepInfra API key in `.env`:

```dotenv
DEEPINFRA_API_KEY=YOUR_API_KEY
```

4. Run the app:

```powershell
python -m streamlit run app.py
```

## Docker

Build and run the app with Docker:

```powershell
docker build -t upwork-api-support-bot .
docker run -p 8501:8501 -e DEEPINFRA_API_KEY="YOUR_API_KEY" upwork-api-support-bot
```

Then open `http://localhost:8501`.

## Deployment options

### Heroku

1. Create a new Heroku app.
2. Push this repository.
3. Set the `DEEPINFRA_API_KEY` config var.

The included `Procfile` will start Streamlit correctly.

### Render / Other container hosts

Use the provided `Dockerfile` and expose port `8501`.

## Notes

- The app now lazy-loads the FAISS vector store and embedding model, so startup is faster and more stable.
- `.env` is ignored now, so do not commit secrets.
- If you previously committed your DeepInfra API key, rotate it immediately.
