class GraphError(Exception):
    """Base exception for the graph package."""


class PlannerError(GraphError):
    """Raised when the planner fails."""


class WorkerError(GraphError):
    """Raised when the worker fails."""


class ReviewerError(GraphError):
    """Raised when the reviewer fails."""
