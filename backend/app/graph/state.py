from typing import TypedDict


class GraphState(TypedDict, total=False):
    message: str
    planner_output: str
    worker_output: str
    reviewer_output: str
    final_output: str
