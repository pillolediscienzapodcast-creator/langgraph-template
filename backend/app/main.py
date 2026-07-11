from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.core.auth import get_auth
from app.graph.workflow import workflow
from app.services.conversations import (
    delete_conversations,
    list_conversations,
    save_conversation,
)

app = FastAPI(title="LangGraph Template")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class GraphRequest(BaseModel):
    message: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/graph")
def graph(request: GraphRequest, auth: dict = Depends(get_auth)) -> dict[str, str]:
    result = workflow.invoke({"message": request.message})
    response = {
        "planner": result["planner_output"],
        "worker": result["worker_output"],
        "reviewer": result["reviewer_output"],
        "final_answer": result["final_output"],
    }
    save_conversation(auth["token"], auth["user_id"], {
        "user_message": request.message,
        "planner_output": response["planner"],
        "worker_output": response["worker"],
        "reviewer_output": response["reviewer"],
        "final_answer": response["final_answer"],
    })
    return response


@app.get("/history")
def history(auth: dict = Depends(get_auth)) -> list:
    return list_conversations(auth["token"], auth["user_id"])


@app.delete("/history")
def clear_history(auth: dict = Depends(get_auth)) -> dict[str, str]:
    delete_conversations(auth["token"], auth["user_id"])
    return {"status": "deleted"}
