import logging
import uuid
from app.logging_config import configure_logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


from fastapi import Request
from app.agents.graph import agent_graph
from langchain_core.messages import HumanMessage


app = FastAPI(
    title="Enterprise AI Assistant",
    version="1.0.0",
)
configure_logging()

logger = logging.getLogger(__name__)

class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        max_length=1000,
        description="Question for the AI assistant",
    )


class ChatResponse(BaseModel):
    answer: str
    request_id: str


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "enterprise-ai-assistant",
    }


@app.post(
    "/chat",
    response_model=ChatResponse,
)
def chat(
    request: ChatRequest,
    http_request: Request,
):

    request_id = str(uuid.uuid4())

    try:
        result = agent_graph.invoke(
            {
                "messages": [
                    HumanMessage(
                        content=request.question
                    )
                ]
            }
        )

        final_message = result["messages"][-1]

        return ChatResponse(
            answer=final_message.content,
            request_id=request_id,
        )

    except Exception as exc:
        logger.exception(
            "AI request failed. request_id=%s",
            request_id,
        )

        raise HTTPException(
            status_code=500,
            detail={
                "message": "Failed to process the AI request.",
                "request_id": request_id,
            },
        ) from exc