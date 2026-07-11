from app.graph.tools.base import Tool
from app.graph.tools.text_statistics import TextStatisticsTool


class ToolRegistry:
    """Simple in-memory registry of tools."""

    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool:
        return self._tools[name]

    def list(self) -> list[str]:
        return list(self._tools)


# Shared registry with the available tools registered automatically.
registry = ToolRegistry()
registry.register(TextStatisticsTool())
