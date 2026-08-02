from typing import Any

from jagi.core.models import FoundationModel


class DummyFoundationModel(FoundationModel):
    def generate(self, prompt: str, **kwargs: Any) -> str:
        return f"Generated response for: {prompt}"

    def embed(self, text: str) -> list[float]:
        return [0.1, 0.2, 0.3]
