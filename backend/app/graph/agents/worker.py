from app.graph.llm.factory import get_provider
from app.graph.state import GraphState
from app.graph.tools.registry import registry
from app.graph.utils.prompt_loader import load_prompt


def worker(state: GraphState) -> GraphState:
    stats = registry.get("text_statistics").execute(state["planner_output"])
    prompt = (
        f"{load_prompt('worker')}\n\n"
        f"{state['planner_output']}\n\n"
        f"Statistiche del testo: {stats}"
    )
    return {"worker_output": get_provider().generate(prompt)}
