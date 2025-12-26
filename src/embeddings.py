from langchain_community.embeddings import HuggingFaceEmbeddings
from .config import EMBEDDING_MODEL


def get_embeddings():
    """Создаёт модель эмбеддингов"""
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )
