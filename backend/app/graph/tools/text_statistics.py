from app.graph.tools.base import Tool


class TextStatisticsTool(Tool):
    """Count characters, words and sentences in a text."""

    name = "text_statistics"
    description = "Return the number of characters, words and sentences of a text."

    def execute(self, text: str) -> dict:
        sentences = text.replace("!", ".").replace("?", ".").split(".")
        return {
            "characters": len(text),
            "words": len(text.split()),
            "sentences": len([s for s in sentences if s.strip()]),
        }
