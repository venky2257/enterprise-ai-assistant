from app.services.document_service import load_pdf, split_text


pdf_path = "data/documents/RAG_Test_Knowledge_Base.pdf"

text = load_pdf(pdf_path)

chunks = split_text(text)

print(f"Total characters: {len(text)}")
print(f"Total chunks: {len(chunks)}")

for index, chunk in enumerate(chunks[:3]):
    print(f"\n--- Chunk {index + 1} ---")
    print(chunk)