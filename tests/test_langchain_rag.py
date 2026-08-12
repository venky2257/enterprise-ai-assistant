from app.services.langchain_rag_service import generate_answer


questions = [
    "How long are raw uploaded files retained?",
    "What is the monthly price of the Professional plan?",
    "How long do access tokens remain valid?",
    "What is the target response time for a SEV-1 incident?",
    "Which plan does Alpine Manufacturing use?",
    "Who is Northstar's CEO?",
]


for question in questions:
    print(f"\n{'=' * 80}")
    print(f"QUESTION: {question}")
    print(f"{'=' * 80}")

    answer = generate_answer(question)

    print("\nANSWER:")
    print(answer)