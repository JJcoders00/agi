from typing import Any

from jagi.core.models import FoundationModel


class LocalModel(FoundationModel):
    """
    Wrapper for a local open-source model (e.g. via HuggingFace or llama.cpp).
    """
    def __init__(self, model_name: str = "meta-llama/Llama-3-8B-Instruct"):
        self.model_name = model_name
        # In a real setup, we would load the weights or connect to a local server (like Ollama) here.
        print(f"Initialized LocalModel with {self.model_name}")

    def generate(self, prompt: str, **kwargs: Any) -> str:
        # Dummy behavior for EXP-001 skeleton
        return "take key" if "key" in prompt else "go east"

    def embed(self, text: str) -> list[float]:
        return [0.0] * 768
