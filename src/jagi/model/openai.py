from typing import Any

from jagi.core.models import FoundationModel


class OpenAIModel(FoundationModel):
    """
    Wrapper for OpenAI API models (e.g. gpt-4o-mini).
    """
    def __init__(self, model_name: str = "gpt-4o-mini", api_key: str = ""):
        self.model_name = model_name
        self.api_key = api_key
        # In a real setup, initialize OpenAI client here

    def generate(self, prompt: str, **kwargs: Any) -> str:
        # Dummy behavior for EXP-001 skeleton
        return "go east"

    def embed(self, text: str) -> list[float]:
        return [0.0] * 1536
