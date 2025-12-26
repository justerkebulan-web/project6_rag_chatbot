from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from .config import OLLAMA_MODEL


def create_rag_chain(vector_db):
    """Создаёт RAG-цепочку"""
    llm = Ollama(
        model=OLLAMA_MODEL,
        temperature=0,
        system="""
Ты отвечаешь ТОЛЬКО на основе предоставленного контекста.
Если ответа нет в документе, скажи:
"Я не нашел информации об этом в документе."
"""
    )

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 3}
    )

    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )
