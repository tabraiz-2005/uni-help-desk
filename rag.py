import json

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config


@st.cache_resource(show_spinner="Loading university documents...")
def load_store():
    index = faiss.read_index(str(config.INDEX_PATH))
    chunks = json.loads(config.CHUNKS_PATH.read_text(encoding="utf-8"))
    if index.ntotal != len(chunks):
        raise ValueError("index.faiss and chunks.json are not from the same run")
    return index, chunks, SentenceTransformer(config.EMBED_MODEL)


def search(question):
    """Return the most relevant chunks, or an empty list."""
    index, chunks, model = load_store()
    vector = model.encode(
        [question], normalize_embeddings=True, convert_to_numpy=True
    ).astype("float32")
    scores, ids = index.search(vector, min(config.TOP_K, len(chunks)))
    return [
        chunks[i]
        for score, i in zip(scores[0], ids[0])
        if i >= 0 and score >= config.MIN_SCORE
    ]
