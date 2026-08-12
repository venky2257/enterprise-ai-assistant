from app.services.vector_store_service import vector_store


def search_documents(
    question: str,
    k: int = 3,
) -> list[str]:
    documents = vector_store.similarity_search(
        question,
        k=k,
    )

    return [document.page_content for document in documents]