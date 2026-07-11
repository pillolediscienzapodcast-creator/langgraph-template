from app.graph.llm.factory import get_provider
from app.graph.state import GraphState
from app.graph.utils.prompt_loader import load_prompt


def reviewer(state: GraphState) -> GraphState:
    prompt = f"{load_prompt('reviewer')}\n\n{state['worker_output']}"
    return {"reviewer_output": get_provider().generate(prompt)}
