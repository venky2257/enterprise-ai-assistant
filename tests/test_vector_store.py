from app.services.document_service import load_pdf, split_text
from app.services.vector_store_service import add_documents


pdf_path = "data/documents/RAG_Test_Knowledge_Base.pdf"

text = load_pdf(pdf_path)

chunks = split_text(text)

print(f"Total chunks: {len(chunks)}")

add_documents(chunks)

print("Documents added to ChromaDB successfully.")