from langchain_core.tools import tool

from app.services.retrieval_service import search_documents


@tool
def search_knowledge_base(question: str) -> str:
    """
    Search the enterprise knowledge base for information
    about Northstar's products, policies, customers, and operations.
    """

    documents = search_documents(
        question,
        k=3,
    )

    if not documents:
        return "No relevant information was found."

    return "\n\n---\n\n".join(documents)