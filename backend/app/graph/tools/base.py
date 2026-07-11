from abc import ABC, abstractmethod


class Tool(ABC):
    """Minimal tool interface."""

    name: str
    description: str

    @abstractmethod
    def execute(self, text: str):
        raise NotImplementedError


class EchoTool(Tool):
    """Example tool that returns the received text."""

    name = "echo"
    description = "Return the received text unchanged."

    def execute(self, text: str) -> str:
        return text
