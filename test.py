from ollama import Client
import psycopg
import os
from ollama import Client


ollama_host = os.environ.get("OLLAMA_HOST")
ollama = Client(host=ollama_host)

def get_embedding_ollama(text: str):
    """Generate embedding using Ollama API."""
    response = ollama.embed(model="nomic-embed-text", input=text)
    return response["embeddings"][0]


conn = psycopg.connect(os.getenv("DATABASE_URL"))
cur = conn.cursor()

emb_compare = get_embedding_ollama("Corpo natureza educação")

query = f"SELECT name, embedding <=> '{emb_compare}' FROM items ORDER BY embedding <=> '{emb_compare}' LIMIT 3;"

cur.execute(query)