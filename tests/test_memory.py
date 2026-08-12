from langchain_core.messages import HumanMessage

from app.agents.graph import agent_graph


thread_id = "demo-conversation-1"


config = {
    "configurable": {
        "thread_id": thread_id,
    }
}


first_question = "Which plan does Alpine Manufacturing use?"


result = agent_graph.invoke(
    {
        "messages": [
            HumanMessage(content=first_question)
        ]
    },
    config=config,
)


print("\nFIRST ANSWER:")
print(result["messages"][-1].content)


second_question = "How much does that plan cost?"


result = agent_graph.invoke(
    {
        "messages": [
            HumanMessage(content=second_question)
        ]
    },
    config=config,
)


print("\nSECOND ANSWER:")
print(result["messages"][-1].content)