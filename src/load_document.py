from langchain_community.document_loaders import PyPDFLoader
from .config import PDF_PATH


def load_document():
    """Загружает PDF-документ"""
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    print(f"Загружено страниц: {len(documents)}")
    return documents
