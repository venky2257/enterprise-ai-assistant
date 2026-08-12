from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from app.agents.agent import (
    agent_node,
    should_continue,
    tool_node,
)
from app.agents.agent_state import AgentState


graph_builder = StateGraph(
    AgentState
)


graph_builder.add_node(
    "agent",
    agent_node,
)


graph_builder.add_node(
    "tools",
    tool_node,
)


graph_builder.add_edge(
    START,
    "agent",
)


graph_builder.add_conditional_edges(
    "agent",
    should_continue,
    {
        "tools": "tools",
        "end": END,
    },
)


graph_builder.add_edge(
    "tools",
    "agent",
)

checkpointer = MemorySaver()

agent_graph = graph_builder.compile(
    checkpointer=checkpointer,
)