from ollama import Client

from app.graph.llm.base import LLMProvider
from app.graph.llm.config import LLM_MODEL, OLLAMA_HOST


class OllamaProvider(LLMProvider):
    def __init__(self) -> None:
        self.client = Client(host=OLLAMA_HOST)

    def generate(self, prompt: str) -> str:
        response = self.client.generate(model=LLM_MODEL, prompt=prompt)
        return response["response"]
