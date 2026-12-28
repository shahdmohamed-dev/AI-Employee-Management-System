from pathlib import Path

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings


BASE_DIR = Path(__file__).resolve().parent.parent
CHROMA_PATH = BASE_DIR / "chroma_db"


def get_vector_store():
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text",
        base_url="http://localhost:11434",
    )

    return Chroma(
        collection_name="employee_profiles_nomic_v1",
        persist_directory=str(CHROMA_PATH),
        embedding_function=embeddings,
    )