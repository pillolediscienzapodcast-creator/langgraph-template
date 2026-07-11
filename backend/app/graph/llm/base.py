class LLMProvider:
    """Minimal LLM provider interface."""

    def generate(self, prompt: str) -> str:
        raise NotImplementedError
