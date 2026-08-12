from app.services.vector_store_service import vector_store


retriever = vector_store.as_retriever(
    search_kwargs={
        "k": 3,
    }
)