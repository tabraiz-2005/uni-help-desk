from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INDEX_PATH = BASE_DIR / "vector_store" / "index.faiss"
CHUNKS_PATH = BASE_DIR / "vector_store" / "chunks.json"

# Must be the same model that built the index
EMBED_MODEL = "all-MiniLM-L6-v2"
GROQ_MODEL = "openai/gpt-oss-120b"

TOP_K = 5          # chunks sent to the LLM
MIN_SCORE = 0.25   # raise to refuse more often, lower to refuse less often
MAX_TOKENS = 1024
MAX_QUESTION_CHARS = 500

NOT_FOUND = "I couldn't find this in the university documents"
