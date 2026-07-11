from app.graph.llm.factory import get_provider
from app.graph.state import GraphState
from app.graph.utils.prompt_loader import load_prompt


def planner(state: GraphState) -> GraphState:
    prompt = f"{load_prompt('planner')}\n\n{state['message']}"
    return {"planner_output": get_provider().generate(prompt)}
