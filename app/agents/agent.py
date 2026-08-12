from langchain_core.messages import SystemMessage

from app.services.llm_service import llm
from langgraph.prebuilt import ToolNode

from app.agents.agent_state import AgentState
from app.config import OPENAI_API_KEY
from app.tools.calculator_tool import calculate
from app.tools.knowledge_tool import search_knowledge_base


tools = [
    search_knowledge_base,
    calculate,
]


llm_with_tools = llm.bind_tools(tools)


SYSTEM_MESSAGE = SystemMessage(
    content="""
You are an enterprise AI assistant.

You have access to two tools:

1. search_knowledge_base:
   Use this for questions about Northstar products,
   policies, customers, and company operations.

2. calculate:
   Use this for arithmetic calculations.

Use the appropriate tool when necessary.

For knowledge-base questions:
- Do not invent information.
- If the knowledge base does not contain the answer,
  clearly state that the information is unavailable.
"""
)


def agent_node(state: AgentState):
    messages = [
        SYSTEM_MESSAGE,
        *state["messages"],
    ]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response],
    }


tool_node = ToolNode(tools)


def should_continue(state: AgentState):
    last_message = state["messages"][-1]

    if last_message.tool_calls:
        return "tools"

    return "end"