from app.graph.llm.base import LLMProvider
from app.graph.llm.config import LLM_PROVIDER
from app.graph.llm.ollama import OllamaProvider

_PROVIDERS = {"ollama": OllamaProvider}


def get_provider() -> LLMProvider:
    """Return the LLM provider configured via LLM_PROVIDER."""
    try:
        return _PROVIDERS[LLM_PROVIDER]()
    except KeyError:
        raise ValueError(f"Unsupported LLM provider: {LLM_PROVIDER}")
