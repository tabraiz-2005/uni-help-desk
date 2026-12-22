# University Help Desk Chatbot

A question-only chatbot that answers from university policy documents using
RAG: FAISS search, sentence-transformers embeddings and a Groq LLM.

## Files

- `app.py`: chat interface
- `rag.py`: loads and searches the FAISS index
- `llm.py`: calls the Groq API
- `config.py`: settings
- `vector_store/`: `index.faiss` and `chunks.json`

## Run locally

1. Install the packages: `pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` containing: `GROQ_API_KEY = "your-key"`
3. Start the app: `streamlit run app.py`

Never commit `secrets.toml`.

## Deploy on Streamlit Community Cloud

1. Push this project to GitHub.
2. Create an app from the repo with `app.py` as the main file.
3. Add `GROQ_API_KEY = "your-key"` under Secrets.

## Update the documents

Rebuild the index, then replace both files in `vector_store/` together.
