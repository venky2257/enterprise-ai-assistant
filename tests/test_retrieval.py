from app.services.retrieval_service import search_documents


questions = [
    "How long are raw uploaded files retained?",
    "What is the monthly price of the Professional plan?",
    "How long do access tokens remain valid?",
    "What is the target response time for a SEV-1 incident?",
    "Which plan does Alpine Manufacturing use?",
]


for question in questions:
    print(f"\n{'=' * 80}")
    print(f"QUESTION: {question}")
    print(f"{'=' * 80}")

    results = search_documents(question, k=3)

    for index, result in enumerate(results):
        print(f"\n--- Result {index + 1} ---")
        print(result)