from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

from app.config import OPENAI_API_KEY


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=OPENAI_API_KEY,
)


vector_store = Chroma(
    collection_name="enterprise_documents",
    embedding_function=embeddings,
    persist_directory="data/chroma",
)

def add_documents(chunks: list[str]) -> None:
    vector_store.add_texts(chunks)