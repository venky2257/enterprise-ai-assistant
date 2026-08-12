from langchain_core.messages import HumanMessage

from app.agents.graph import agent_graph


questions = [
    "Which plan does Alpine Manufacturing use?",
    "What is 90 plus 45?",
    "Who is Northstar's CEO?",
    "What is the Professional plan price?",
]

config = {
    "configurable": {
        "thread_id": "test-agent-1"
    }
}

for question in questions:
    print(f"\n{'=' * 80}")
    print(f"QUESTION: {question}")
    print(f"{'=' * 80}")

    result = agent_graph.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config=config,
    )

    final_message = result["messages"][-1]

    print("\nANSWER:")
    print(final_message.content)