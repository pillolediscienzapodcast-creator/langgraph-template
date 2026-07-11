from langgraph.graph import END, START, StateGraph

from app.graph.agents.planner import planner
from app.graph.agents.reviewer import reviewer
from app.graph.agents.worker import worker
from app.graph.state import GraphState


def finalize(state: GraphState) -> GraphState:
    return {"final_output": state["reviewer_output"]}


def build_workflow():
    graph = StateGraph(GraphState)
    graph.add_node("planner", planner)
    graph.add_node("worker", worker)
    graph.add_node("reviewer", reviewer)
    graph.add_node("finalize", finalize)

    graph.add_edge(START, "planner")
    graph.add_edge("planner", "worker")
    graph.add_edge("worker", "reviewer")
    graph.add_edge("reviewer", "finalize")
    graph.add_edge("finalize", END)

    return graph.compile()


workflow = build_workflow()
