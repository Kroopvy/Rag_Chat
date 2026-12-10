import os
def _env(name):
    # strip stray spaces/newlines/quotes that sneak into .env values
    value = os.environ.get(name)
    return value.strip().strip('"').strip("'") if value else None

HF_TOKEN = _env("HF_TOKEN")
GROQ_API_KEY = _env("GROQ_API_KEY")

GROQ_MODEL="openai/gpt-oss-20b"
HUGGINGFACE_REPO_ID="meta-llama/Llama-3.1-8B-Instruct"  # unused now; kept for reference
DB_FAISS_PATH="vectorstore/db_faiss"
DATA_PATH="data/"
CHUNK_SIZE=500
CHUNK_OVERLAP=50