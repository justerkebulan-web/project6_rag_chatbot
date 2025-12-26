def ask_question(chain, question):
    result = chain.invoke(question)

    answer = result["result"].strip()

    print("\n✅ Ответ:")
    print(answer)

    # Если модель отказалась — не показываем контекст
    if answer.lower().startswith("я не нашел информации"):
        return

    print("\n📚 Контекст, использованный для ответа:")

    seen_pages = set()
    idx = 1

    for doc in result["source_documents"]:
        page = doc.metadata.get("page")

        # защита от дублей
        if page in seen_pages:
            continue
        seen_pages.add(page)

        # делаем нумерацию страниц "по-человечески"
        page_human = page + 1 if isinstance(page, int) else "N/A"

        snippet = doc.page_content.strip().replace("\n", " ")
        snippet = snippet[:120] + "..." if len(snippet) > 120 else snippet

        print(f"[{idx}] Стр. {page_human} — \"{snippet}\"")
        idx += 1
