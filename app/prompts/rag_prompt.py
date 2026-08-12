from langchain_core.prompts import ChatPromptTemplate


rag_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an enterprise knowledge assistant.

Answer the user's question using ONLY the provided context.

Rules:
- Do not use outside knowledge.
- Do not invent or assume information.
- If the answer cannot be found in the provided context,
  say: "I couldn't find that information in the provided documents."
- Keep the answer concise and factual.
""",
        ),
        (
            "human",
            """
Context:

{context}

Question:

{question}
""",
        ),
    ]
)