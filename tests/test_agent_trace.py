from langchain_core.messages import HumanMessage

from app.agents.graph import agent_graph


question = "Which plan does Alpine Manufacturing use?"


result = agent_graph.invoke(
    {
        "messages": [
            HumanMessage(content=question)
        ]
    }
)


print("\n===== AGENT TRACE =====")

for index, message in enumerate(result["messages"]):
    print(f"\n--- Message {index + 1} ---")
    print(f"Type: {message.type}")
    print(f"Content: {message.content}")

    if getattr(message, "tool_calls", None):
        print(f"Tool calls: {message.tool_calls}")