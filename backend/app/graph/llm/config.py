import os

# Provider selection. For now only "ollama" is supported.
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")

# Ollama configuration. Model is read from the environment.
OLLAMA_HOST = "http://localhost:11434"
LLM_MODEL = os.getenv("LLM_MODEL", "qwen2.5:3b")
