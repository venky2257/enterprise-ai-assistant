from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from app.prompts.rag_prompt import rag_prompt
from app.services.llm_service import llm
from app.services.retriever_service import retriever


def format_documents(documents) -> str:
    return "\n\n---\n\n".join(
        document.page_content
        for document in documents
    )


rag_chain = (
    {
        "context": retriever | format_documents,
        "question": RunnablePassthrough(),
    }
    | rag_prompt
    | llm
    | StrOutputParser()
)


def generate_answer(question: str) -> str:
    return rag_chain.invoke(question)

