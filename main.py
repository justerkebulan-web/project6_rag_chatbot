from src.load_document import load_document
from src.split_text import split_text
from src.vector_db import create_vector_db
from src.rag_chain import create_rag_chain
from src.ask import ask_question


def main():
    documents = load_document()
    chunks = split_text(documents)

    vector_db = create_vector_db(chunks)
    rag_chain = create_rag_chain(vector_db)

    while True:
        question = input("\nВведите вопрос (exit для выхода): ")
        if question.lower() == "exit":
            break

        ask_question(rag_chain, question)


if __name__ == "__main__":
    main()
