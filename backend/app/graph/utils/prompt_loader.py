from pathlib import Path

PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"


def load_prompt(name: str) -> str:
    """Read a Markdown prompt and return its content as a string."""
    return (PROMPTS_DIR / f"{name}.md").read_text(encoding="utf-8").strip()
