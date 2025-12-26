import os
from langchain_community.vectorstores import Chroma
from .config import VECTORSTORE_DIR
from .embeddings import get_embeddings


def create_vector_db(chunks):
    """Создаёт или загружает векторную базу"""
    embeddings = get_embeddings()

    if os.path.exists(VECTORSTORE_DIR):
        print("Использую сохранённую векторную базу")
        return Chroma(
            persist_directory=VECTORSTORE_DIR,
            embedding_function=embeddings
        )

    print("Создаю новую векторную базу")
    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=VECTORSTORE_DIR
    )
